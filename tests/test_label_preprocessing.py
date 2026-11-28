from __future__ import annotations

import contextlib
import io
import json
import os
import tempfile
import unittest
import xml.etree.ElementTree as ET
from urllib.error import HTTPError
from pathlib import Path
from unittest.mock import patch

from bpmndiff.cli import main
from bpmndiff.label_preprocessing import (
    LabelPreprocessingError,
    preprocess_models,
    write_preprocessed_copy,
)
from bpmndiff.llm import LLMAdjudicator, LLMRequestError
from bpmndiff.model import Edge, Node, ProcessModel
from bpmndiff.parsers import load_model
from bpmndiff.report import render_markdown, render_text


def make_model(model_id: str, label: str) -> ProcessModel:
    model = ProcessModel(id=f"{model_id}-process", name=f"{model_id} process", fmt="bpmn")
    model.add_node(Node(f"{model_id}1", label, "task"))
    model.add_node(Node(f"{model_id}2", "", "start"))
    model.add_node(Node(f"{model_id}3", "", "end"))
    model.add_edge(Edge(f"{model_id}e1", f"{model_id}2", f"{model_id}1"))
    model.add_edge(Edge(f"{model_id}e2", f"{model_id}1", f"{model_id}3"))
    return model


class FakeLLM:
    model = "test-model"

    def __init__(self, response: object):
        self.response = response
        self.system_prompt = ""
        self.user_prompt = ""

    def complete_json(self, system_prompt: str, user_prompt: str) -> object:
        self.system_prompt = system_prompt
        self.user_prompt = user_prompt
        return self.response


def response_item(
    reference: str,
    label: str,
    confidence: str = "high",
    category: str = "synonymy",
) -> dict[str, str]:
    return {
        "ref": reference,
        "normalized_label": label,
        "category": category,
        "confidence": confidence,
        "reason": "Use the preferred business term.",
    }


class LabelPreprocessingTests(unittest.TestCase):
    def test_normalizes_equivalent_labels_and_keeps_model_ids(self):
        reference = make_model("a", "Check Invoice")
        variant = make_model("b", "Inspect Invoice")
        llm = FakeLLM(
            {
                "elements": [
                    response_item("A-0001", "Verify Invoice"),
                    response_item("B-0001", "Verify Invoice"),
                ]
            }
        )

        decisions = preprocess_models([reference, variant], llm)

        self.assertEqual(reference.nodes["a1"].name, "Verify Invoice")
        self.assertEqual(variant.nodes["b1"].name, "Verify Invoice")
        self.assertEqual(reference.nodes["a1"].id, "a1")
        self.assertEqual(variant.nodes["b1"].id, "b1")
        self.assertEqual(sum(decision.changed for decision in decisions), 2)
        self.assertIn("isolated_element", llm.system_prompt)
        self.assertIn("predecessors", llm.user_prompt)

    def test_low_confidence_suggestion_is_not_applied(self):
        reference = make_model("a", "Check Invoice")
        variant = make_model("b", "Inspect Invoice")
        llm = FakeLLM(
            {
                "elements": [
                    response_item("A-0001", "Verify Invoice"),
                    response_item("B-0001", "Verify Invoice", confidence="low"),
                ]
            }
        )

        decisions = preprocess_models([reference, variant], llm)

        self.assertEqual(variant.nodes["b1"].name, "Inspect Invoice")
        variant_decision = next(item for item in decisions if item.side == "B")
        self.assertEqual(variant_decision.suggested_label, "Verify Invoice")
        self.assertEqual(variant_decision.final_label, "Inspect Invoice")
        self.assertFalse(variant_decision.changed)

    def test_identity_category_preserves_original_label(self):
        model = make_model("a", "Verify Invoice")
        decisions = preprocess_models(
            [model, make_model("b", "Verify Invoice")],
            FakeLLM(
                {
                    "elements": [
                        response_item(
                            "A-0001", "Approve Invoice", category="identity"
                        ),
                        response_item(
                            "B-0001", "Approve Invoice", category="identity"
                        ),
                    ]
                }
            ),
        )

        self.assertEqual(model.nodes["a1"].name, "Verify Invoice")
        self.assertFalse(decisions[0].changed)

    def test_incomplete_response_fails_without_mutating_models(self):
        reference = make_model("a", "Check Invoice")
        variant = make_model("b", "Inspect Invoice")
        llm = FakeLLM({"elements": [response_item("A-0001", "Verify Invoice")]})

        with self.assertRaisesRegex(LabelPreprocessingError, "omitted element refs"):
            preprocess_models([reference, variant], llm)

        self.assertEqual(reference.nodes["a1"].name, "Check Invoice")
        self.assertEqual(variant.nodes["b1"].name, "Inspect Invoice")

    def test_missing_api_key_fails_explicitly_without_network_access(self):
        with patch.dict(
            os.environ,
            {"BPMNDIFF_LLM_API_KEY": "", "OPENAI_API_KEY": ""},
        ):
            with patch("bpmndiff.llm._read_dotenv", return_value={}):
                with self.assertRaisesRegex(
                    LabelPreprocessingError, "API key is missing"
                ):
                    preprocess_models(
                        [
                            make_model("a", "Check Invoice"),
                            make_model("b", "Inspect Invoice"),
                        ],
                        LLMAdjudicator(api_key=""),
                    )

    def test_dotenv_values_load_and_process_environment_takes_precedence(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            dotenv_path = Path(temp_dir) / ".env"
            dotenv_path.write_text(
                'BPMNDIFF_LLM_API_KEY="dotenv-test-key"\n'
                "BPMNDIFF_LLM_MODEL=dotenv-model\n"
                "BPMNDIFF_LLM_URL='https://example.invalid/v1/chat/completions'\n",
                encoding="utf-8",
            )
            with patch("bpmndiff.llm.Path.cwd", return_value=Path(temp_dir)):
                with patch.dict(
                    os.environ,
                    {
                        "BPMNDIFF_LLM_API_KEY": "",
                        "OPENAI_API_KEY": "",
                        "BPMNDIFF_LLM_MODEL": "environment-model",
                        "BPMNDIFF_LLM_URL": "",
                    },
                ):
                    client = LLMAdjudicator()

        self.assertEqual(client.api_key, "dotenv-test-key")
        self.assertEqual(client.model, "environment-model")
        self.assertEqual(
            client.url, "https://example.invalid/v1/chat/completions"
        )

    def test_openai_compatible_response_is_parsed_without_network_access(self):
        body = json.dumps(
            {"choices": [{"message": {"content": '{"elements": []}'}}]}
        ).encode("utf-8")
        with patch("bpmndiff.llm.urllib.request.urlopen", return_value=io.BytesIO(body)):
            response = LLMAdjudicator(api_key="test-key").complete_json(
                "system prompt", "user prompt"
            )

        self.assertEqual(response, {"elements": []})

    def test_http_error_includes_provider_message_without_leaking_key(self):
        body = json.dumps(
            {"error": {"message": "Rate limit for test-secret-key exceeded"}}
        ).encode("utf-8")
        http_error = HTTPError(
            "https://example.invalid/chat/completions",
            429,
            "Too Many Requests",
            None,
            io.BytesIO(body),
        )
        with patch("bpmndiff.llm.urllib.request.urlopen", side_effect=http_error):
            with self.assertRaises(LLMRequestError) as raised:
                LLMAdjudicator(api_key="test-secret-key").complete_json(
                    "system prompt", "user prompt"
                )

        self.assertIn("HTTP 429", str(raised.exception))
        self.assertIn("Rate limit for [redacted] exceeded", str(raised.exception))
        self.assertNotIn("test-secret-key", str(raised.exception))

    def test_copy_changes_only_named_flow_node_and_preserves_namespaces(self):
        xml = """<?xml version="1.0"?>
<definitions xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL"
             xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
             xmlns:xsd="http://www.w3.org/2001/XMLSchema">
  <process id="a-process" name="Example">
    <task id="a1" name="Old label" xsi:type="xsd:string" />
    <startEvent id="a2" />
    <sequenceFlow id="a-edge" name="Keep flow label" sourceRef="a2" targetRef="a1" />
  </process>
</definitions>
"""
        model = make_model("a", "Old label")
        decisions = preprocess_models(
            [model, make_model("b", "Other label")],
            FakeLLM(
                {
                    "elements": [
                        response_item("A-0001", "New label"),
                        response_item("B-0001", "Other label"),
                    ]
                }
            ),
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "source.bpmn"
            destination = Path(temp_dir) / "normalized.bpmn"
            source.write_text(xml, encoding="utf-8")
            write_preprocessed_copy(source, destination, model, "A", decisions)

            root = ET.parse(destination).getroot()
            task = next(item for item in root.iter() if item.tag.endswith("task"))
            flow = next(
                item for item in root.iter() if item.tag.endswith("sequenceFlow")
            )
            self.assertEqual(task.attrib["id"], "a1")
            self.assertEqual(task.attrib["name"], "New label")
            self.assertEqual(flow.attrib["name"], "Keep flow label")
            self.assertEqual(
                task.attrib["{http://www.w3.org/2001/XMLSchema-instance}type"],
                "xsd:string",
            )
            self.assertIn("xmlns:xsd=", destination.read_text(encoding="utf-8"))

    def test_copy_supports_xpdl_activity_labels(self):
        xml = """<?xml version="1.0"?>
<Package xmlns="http://www.wfmc.org/2009/XPDL2.2">
  <WorkflowProcesses>
    <WorkflowProcess Id="xpdl-process" Name="Example">
      <Activities>
        <Activity Id="xpdl-task" Name="Old label">
          <Implementation><Task /></Implementation>
        </Activity>
      </Activities>
    </WorkflowProcess>
  </WorkflowProcesses>
</Package>
"""
        model = ProcessModel(id="xpdl-process", name="Example", fmt="xpdl")
        model.add_node(Node("xpdl-task", "Old label", "task"))
        decisions = preprocess_models(
            [model, make_model("b", "Other label")],
            FakeLLM(
                {
                    "elements": [
                        response_item("A-0001", "New label"),
                        response_item("B-0001", "Other label"),
                    ]
                }
            ),
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "source.xpdl"
            destination = Path(temp_dir) / "normalized.xpdl"
            source.write_text(xml, encoding="utf-8")
            write_preprocessed_copy(source, destination, model, "A", decisions)

            normalized = load_model(str(destination))
            self.assertEqual(normalized.nodes["xpdl-task"].name, "New label")
            self.assertEqual(normalized.nodes["xpdl-task"].id, "xpdl-task")

    def test_pairwise_cli_preprocesses_before_diff(self):
        xml = """<definitions xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL">
  <process id="{process_id}" name="Example">
    <task id="{node_id}" name="{label}" />
    <startEvent id="{node_id}-start" />
    <sequenceFlow id="{node_id}-flow" sourceRef="{node_id}-start" targetRef="{node_id}" />
  </process>
</definitions>"""
        llm = FakeLLM(
            {
                "elements": [
                    response_item("A-0001", "Verify Invoice"),
                    response_item("B-0001", "Verify Invoice"),
                ]
            }
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            paths = []
            for side, label in (("a", "Check Invoice"), ("b", "Approve Loan")):
                path = Path(temp_dir) / f"{side}.bpmn"
                path.write_text(
                    xml.format(
                        process_id=f"{side}-process",
                        node_id=f"{side}1",
                        label=label,
                    ),
                    encoding="utf-8",
                )
                paths.append(str(path))

            output = io.StringIO()
            with patch("bpmndiff.cli.LLMAdjudicator", return_value=llm):
                with contextlib.redirect_stdout(output):
                    status = main(
                        [*paths, "--preprocess-labels", "--format", "json", "--no-bisimulation"]
                    )

        self.assertEqual(status, 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result["label_preprocessing"]["changed_labels"], 2)
        self.assertEqual(
            [
                decision["final_label"]
                for decision in result["label_preprocessing"]["decisions"]
            ],
            ["Verify Invoice", "Verify Invoice"],
        )
        self.assertEqual(result["operations"], [])
        self.assertIn("## Label preprocessing", render_markdown(result))
        self.assertIn("Label preprocessing: 2 changed", render_text(result))

    def test_standalone_cli_writes_copies_and_audit(self):
        xml = """<definitions xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL">
  <process id="{process_id}" name="Example">
    <task id="{node_id}" name="{label}" />
    <startEvent id="{node_id}-start" />
    <sequenceFlow id="{node_id}-flow" sourceRef="{node_id}-start" targetRef="{node_id}" />
  </process>
</definitions>"""
        llm = FakeLLM(
            {
                "elements": [
                    response_item("A-0001", "Verify Invoice"),
                    response_item("B-0001", "Verify Invoice"),
                ]
            }
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            sources = []
            for side, label in (("a", "Check Invoice"), ("b", "Inspect Invoice")):
                path = root / f"{side}.bpmn"
                path.write_text(
                    xml.format(
                        process_id=f"{side}-process",
                        node_id=f"{side}1",
                        label=label,
                    ),
                    encoding="utf-8",
                )
                sources.append(str(path))
            output_dir = root / "normalized"
            output = io.StringIO()
            with patch("bpmndiff.cli.LLMAdjudicator", return_value=llm):
                with contextlib.redirect_stdout(output):
                    status = main(
                        [
                            "preprocess-labels",
                            *sources,
                            "--out-dir",
                            str(output_dir),
                        ]
                    )

            self.assertEqual(status, 0)
            self.assertEqual(
                json.loads(
                    (output_dir / "label_preprocessing.json").read_text(
                        encoding="utf-8"
                    )
                )["changed_labels"],
                2,
            )
            for output_path in (
                output_dir / "A_a.preprocessed.bpmn",
                output_dir / "B_b.preprocessed.bpmn",
            ):
                root_element = ET.parse(output_path).getroot()
                task = next(item for item in root_element.iter() if item.tag.endswith("task"))
                self.assertEqual(task.attrib["name"], "Verify Invoice")


if __name__ == "__main__":
    unittest.main()
