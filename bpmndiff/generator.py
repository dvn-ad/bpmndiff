"""Deterministic synthetic mutation dataset for BPMN model comparison.

The generator starts from real diagrams in the converted-XPDL dataset and
injects a controlled number of changes (``k = 1, 2, 4``).  Every base is emitted
twice per ``k``:

* ``keep``   — element IDs are preserved;
* ``newids`` — every XML ID is regenerated, simulating a full re-export.

Each variant ships with a ``change-v1`` ground truth.  The ground truth is an
*ideal* change set: it is derived from element identity that the generator
knows, not from the alignment engine under test.

Only the standard library is used, matching the rest of the project.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import xml.etree.ElementTree as ET
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from .alignment import label_similarity, normalize_label
from .contract import validate_change_record
from .model import ProcessModel
from .parsers import load_model

# ---------------------------------------------------------------------------
# XML namespaces
# ---------------------------------------------------------------------------
BPMN_NS = "http://www.omg.org/spec/BPMN/20100524/MODEL"
DC_NS = "http://www.omg.org/spec/DD/20100524/DC"
DI_NS = "http://www.omg.org/spec/DD/20100524/DI"
BPMNDI_NS = "http://www.omg.org/spec/BPMN/20100524/DI"
XSD_NS = "http://www.w3.org/2001/XMLSchema"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"
BIZAGI_NS = "http://www.bizagi.com/bpmn20"

_NAMESPACES = (
    ("", BPMN_NS),
    ("dc", DC_NS),
    ("di", DI_NS),
    ("bpmndi", BPMNDI_NS),
    ("xsd", XSD_NS),
    ("xsi", XSI_NS),
    ("bizagi", BIZAGI_NS),
)


def _register_namespaces() -> None:
    for prefix, uri in _NAMESPACES:
        ET.register_namespace(prefix, uri)


_register_namespaces()

_NODE_TAGS = {
    "task",
    "userTask",
    "serviceTask",
    "scriptTask",
    "sendTask",
    "receiveTask",
    "manualTask",
    "businessRuleTask",
    "callActivity",
    "subProcess",
    "adHocSubProcess",
    "transaction",
    "startEvent",
    "endEvent",
    "intermediateCatchEvent",
    "intermediateThrowEvent",
    "boundaryEvent",
    "exclusiveGateway",
    "parallelGateway",
    "inclusiveGateway",
    "eventBasedGateway",
    "complexGateway",
}

_IDREF_ATTRIBUTES = {
    "sourceRef",
    "targetRef",
    "bpmnElement",
    "processRef",
    "dataStoreRef",
    "attachedToRef",
    "default",
    "labelStyle",
    "calledElement",
}

_IDREF_TEXT_TAGS = {"incoming", "outgoing", "flowNodeRef", "sourceRef", "targetRef"}

_CATEGORY_NAMES = {
    1: "Steps (tasks and events)",
    2: "Actors (lanes and pools)",
    3: "Sequence, flow, and branching",
    4: "Sub-process structure",
    5: "Data and cross-pool communication",
}

_LEGACY_TYPES = {
    "INSERT_NODE": "INSERT",
    "DELETE_NODE": "DELETE",
    "RENAME_NODE": "RENAME",
    "NODE_TYPE_CHANGE": "CHANGE_TYPE",
    "MOVE_LANE": "CHANGE_SWIMLANE",
    "RENAME_LANE": "RENAME_SWIMLANE",
    "GATEWAY_TYPE_CHANGE": "CHANGE_GATEWAY_TYPE",
}

_ELEMENT_OF = {
    "INSERT_NODE": "node",
    "DELETE_NODE": "node",
    "RENAME_NODE": "node",
    "NODE_TYPE_CHANGE": "node",
    "MARKER_CHANGE": "node",
    "BOUNDARY_CHANGE": "boundary_event",
    "MOVE_LANE": "swimlane",
    "RENAME_LANE": "swimlane",
    "INSERT_LANE": "swimlane",
    "DELETE_LANE": "swimlane",
    "GATEWAY_TYPE_CHANGE": "gateway",
    "INSERT_FLOW": "flow",
    "DELETE_FLOW": "flow",
    "FLOW_CONDITION_CHANGE": "flow",
    "REORDER": "node",
    "PARALLELIZE": "node",
    "SEQUENTIALIZE": "node",
    "EXTRACT_SUBPROCESS": "subprocess",
    "INLINE_SUBPROCESS": "subprocess",
    "MESSAGE_FLOW_CHANGE": "message_flow",
    "DATA_CHANGE": "data",
}

_CATEGORY_OF = {
    "INSERT_NODE": 1,
    "DELETE_NODE": 1,
    "RENAME_NODE": 1,
    "NODE_TYPE_CHANGE": 1,
    "MARKER_CHANGE": 1,
    "BOUNDARY_CHANGE": 1,
    "MOVE_LANE": 2,
    "RENAME_LANE": 2,
    "INSERT_LANE": 2,
    "DELETE_LANE": 2,
    "GATEWAY_TYPE_CHANGE": 3,
    "INSERT_FLOW": 3,
    "DELETE_FLOW": 3,
    "FLOW_CONDITION_CHANGE": 3,
    "REORDER": 3,
    "PARALLELIZE": 3,
    "SEQUENTIALIZE": 3,
    "EXTRACT_SUBPROCESS": 4,
    "INLINE_SUBPROCESS": 4,
    "MESSAGE_FLOW_CHANGE": 5,
    "DATA_CHANGE": 5,
}

DEFAULT_BASES = ("56", "57", "58", "63", "65")
ID_POLICIES = ("keep", "newids")
K_VALUES = (1, 2, 4)


class GeneratorError(RuntimeError):
    """Raised when a base diagram cannot support the requested mutations."""


# ---------------------------------------------------------------------------
# XML helpers
# ---------------------------------------------------------------------------
def _q(tag: str) -> str:
    return f"{{{BPMN_NS}}}{tag}"


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _is_node_element(element: ET.Element) -> bool:
    return _local(element.tag) in _NODE_TAGS


def _main_process(root: ET.Element) -> ET.Element:
    processes = [child for child in list(root) if _local(child.tag) == "process"]
    if not processes:
        raise GeneratorError("base diagram contains no <process>")

    def score(process: ET.Element) -> int:
        return sum(1 for child in list(process) if _is_node_element(child))

    return max(processes, key=score)


def _sync_io(process: ET.Element) -> None:
    """Rebuild BPMN ``incoming``/``outgoing`` children from sequence flows.

    The generator changes endpoints in several mutations.  Rebuilding the
    cross-references is less error-prone than patching them in every mutation.
    The parser does not read these children, but keeping them correct preserves
    a valid, tool-openable BPMN document.
    """
    nodes = {
        element.get("id"): element
        for element in list(process)
        if _is_node_element(element) and element.get("id")
    }
    for element in nodes.values():
        for child in list(element):
            if _local(child.tag) in {"incoming", "outgoing"}:
                element.remove(child)

    for flow in list(process):
        if _local(flow.tag) != "sequenceFlow":
            continue
        source = nodes.get(flow.get("sourceRef", ""))
        target = nodes.get(flow.get("targetRef", ""))
        if source is not None:
            ET.SubElement(source, _q("outgoing")).text = flow.get("id", "")
        if target is not None:
            ET.SubElement(target, _q("incoming")).text = flow.get("id", "")


# ---------------------------------------------------------------------------
# Mutation planning
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class MutationSpec:
    kind: str
    params: dict[str, Any] = field(default_factory=dict)


_BASE_PRIORITIES = (
    # 56
    (
        "rename_node",
        "insert_node",
        "node_type_change",
        "rename_lane",
        "marker_change",
        "move_lane",
        "gateway_type_change",
        "flow_condition_change",
        "data_change",
        "insert_flow",
        "delete_node",
        "rename_node_synonym",
    ),
    # 57
    (
        "insert_node",
        "delete_node",
        "flow_condition_change",
        "data_change",
        "rename_node",
        "marker_change",
        "move_lane",
        "rename_lane",
        "insert_flow",
        "node_type_change",
        "rename_node_synonym",
        "gateway_type_change",
    ),
    # 58
    (
        "marker_change",
        "move_lane",
        "rename_node_synonym",
        "insert_flow",
        "rename_lane",
        "node_type_change",
        "delete_node",
        "insert_node",
        "data_change",
        "flow_condition_change",
        "gateway_type_change",
        "rename_node",
    ),
    # 63
    (
        "node_type_change",
        "rename_node",
        "gateway_type_change",
        "insert_node",
        "delete_node",
        "flow_condition_change",
        "marker_change",
        "move_lane",
        "rename_lane",
        "data_change",
        "insert_flow",
        "rename_node_synonym",
    ),
    # 65
    (
        "flow_condition_change",
        "gateway_type_change",
        "insert_node",
        "delete_node",
        "rename_lane",
        "insert_flow",
        "rename_node",
        "node_type_change",
        "marker_change",
        "move_lane",
        "data_change",
        "rename_node_synonym",
    ),
)


_MOVED_NOUNS = {
    "patient": "client",
    "room": "ward",
    "transaction": "appointment",
    "triage": "admission",
    "payment": "billing",
    "medical": "clinical",
    "database": "records",
    "information": "details",
    "query": "search",
    "registration": "admission",
}

_SYNONYM_SWAPS = {
    "wants": "needs",
    "displays": "shows",
    "queries": "searches",
    "selects": "chooses",
    "saves": "stores",
    "enters": "inputs",
    "enter": "input",
    "reads": "views",
    "prints": "outputs",
    "creates": "makes",
}

_LANE_NEW_NAMES = {
    "FO": "Front Office",
    "ED": "Emergency Desk",
    "Cashier": "Cashier Desk",
    "System": "Back Office",
}


def _meaning_rename(name: str) -> str:
    lowered = name.lower()
    for token, replacement in _MOVED_NOUNS.items():
        if token in lowered:
            return name.replace(token, replacement).replace(token.title(), replacement.title())
    return f"{name} after verification"


def _synonym_rename(name: str) -> str:
    for token, replacement in _SYNONYM_SWAPS.items():
        if token in name.lower():
            return name.replace(token, replacement).replace(token.title(), replacement.title())
    return f"Review {name}"


def _unique_name(candidate: str, existing: Iterable[str]) -> str:
    names = {normalize_label(name) for name in existing if name.strip()}
    if normalize_label(candidate) not in names:
        return candidate
    for qualifier in (" (additional)", " (alternate)", " (supplemental)"):
        alternative = f"{candidate}{qualifier}"
        if normalize_label(alternative) not in names:
            return alternative
    raise GeneratorError(f"unable to create a unique descriptive label for {candidate!r}")


def _process_label_profile(reference: ProcessModel) -> dict[str, str]:
    context = " ".join(node.name.lower() for node in reference.nodes.values())
    if "triage" in context or "emergency" in context:
        return {
            "slug": "Emergency_Triage",
            "task": "Confirm triage assessment",
            "data": "Triage Assessment",
            "data_id": "Mut_Triage_Assessment",
            "lane": "Triage Nurse",
            "lane_id": "Mut_Triage_Nurse_Lane",
            "fixture_lane": "Triage Review",
            "fixture_lane_id": "Mut_Triage_Review_Lane",
            "boundary": "Triage response deadline reached",
            "boundary_id": "Mut_Triage_Deadline",
            "message": "Triage assessment request",
            "message_id": "Mut_Triage_Assessment_Request",
            "split": "Start triage assessment",
            "join": "Triage assessment complete",
            "subprocess": "Assess emergency triage",
            "condition": "triageStatus = 'Ready'",
        }
    if "payment" in context or "transaction" in context:
        return {
            "slug": "Patient_Payment",
            "task": "Verify payment details",
            "data": "Patient Payment Record",
            "data_id": "Mut_Patient_Payment_Record",
            "lane": "Payment Review",
            "lane_id": "Mut_Payment_Review_Lane",
            "fixture_lane": "Payment Review",
            "fixture_lane_id": "Mut_Payment_Review_Fixture_Lane",
            "boundary": "Payment processing deadline reached",
            "boundary_id": "Mut_Payment_Deadline",
            "message": "Payment authorization request",
            "message_id": "Mut_Payment_Authorization_Request",
            "split": "Start payment verification",
            "join": "Payment verification complete",
            "subprocess": "Process patient payment",
            "condition": "paymentStatus = 'Approved'",
        }
    if "room" in context:
        return {
            "slug": "Room_Search",
            "task": "Capture room requirements",
            "data": "Room Search Request",
            "data_id": "Mut_Room_Search_Request",
            "lane": "Room Coordinator",
            "lane_id": "Mut_Room_Coordinator_Lane",
            "fixture_lane": "Room Review",
            "fixture_lane_id": "Mut_Room_Review_Lane",
            "boundary": "Room search deadline reached",
            "boundary_id": "Mut_Room_Search_Deadline",
            "message": "Room search request",
            "message_id": "Mut_Room_Search_Message",
            "split": "Start room search",
            "join": "Room search complete",
            "subprocess": "Retrieve room availability",
            "condition": "roomStatus = 'Available'",
        }
    if "update" in context and "patient" in context:
        return {
            "slug": "Patient_Record_Update",
            "task": "Validate patient information",
            "data": "Updated Patient Record",
            "data_id": "Mut_Updated_Patient_Record",
            "lane": "Medical Records Clerk",
            "lane_id": "Mut_Medical_Records_Clerk_Lane",
            "fixture_lane": "Patient Records Review",
            "fixture_lane_id": "Mut_Patient_Records_Review_Lane",
            "boundary": "Patient record update deadline reached",
            "boundary_id": "Mut_Patient_Record_Deadline",
            "message": "Patient information update request",
            "message_id": "Mut_Patient_Update_Request",
            "split": "Start patient record review",
            "join": "Patient record review complete",
            "subprocess": "Update patient information",
            "condition": "recordStatus = 'Verified'",
        }
    if "patient" in context and "search" in context:
        return {
            "slug": "Patient_Search",
            "task": "Verify patient search criteria",
            "data": "Patient Search Request",
            "data_id": "Mut_Patient_Search_Request",
            "lane": "Records Clerk",
            "lane_id": "Mut_Records_Clerk_Lane",
            "fixture_lane": "Patient Records",
            "fixture_lane_id": "Mut_Patient_Records_Lane",
            "boundary": "Patient search deadline reached",
            "boundary_id": "Mut_Patient_Search_Deadline",
            "message": "Patient search request",
            "message_id": "Mut_Patient_Search_Message",
            "split": "Start patient search",
            "join": "Patient search complete",
            "subprocess": "Retrieve patient search results",
            "condition": "searchStatus = 'Complete'",
        }
    return {
        "slug": "Service_Request",
        "task": "Review service request details",
        "data": "Service Request",
        "data_id": "Mut_Service_Request",
        "lane": "Service Coordinator",
        "lane_id": "Mut_Service_Coordinator_Lane",
        "fixture_lane": "Request Review",
        "fixture_lane_id": "Mut_Request_Review_Lane",
        "boundary": "Service request deadline reached",
        "boundary_id": "Mut_Service_Request_Deadline",
        "message": "Service request",
        "message_id": "Mut_Service_Request_Message",
        "split": "Start request review",
        "join": "Request review complete",
        "subprocess": "Process service request",
        "condition": "requestStatus = 'Approved'",
    }


def _free_tasks(
    reference: ProcessModel, used: set[str], *, unique_only: bool = False
) -> list:
    names = Counter(node.name for node in reference.nodes.values())
    tasks = [
        node
        for node in reference.nodes.values()
        if node.kind == "task"
        and node.id not in used
        and node.name.strip()
        and "invisible" not in node.name.lower()
        and (not unique_only or names[node.name] == 1)
    ]
    return sorted(tasks, key=lambda node: node.id)


def _free_edges(reference: ProcessModel, used: set[str]) -> list:
    edges = [
        edge
        for edge in reference.edges
        if edge.id not in used and not edge.is_default
    ]
    return sorted(edges, key=lambda edge: edge.id)


def _free_task_edge(
    reference: ProcessModel,
    used_nodes: set[str],
    used_edges: set[str],
    *,
    linear: bool = False,
) -> Any | None:
    for edge in sorted(reference.edges, key=lambda item: item.id):
        source = reference.nodes[edge.source]
        target = reference.nodes[edge.target]
        if (
            edge.id in used_edges
            or source.kind != "task"
            or target.kind != "task"
            or source.id in used_nodes
            or target.id in used_nodes
        ):
            continue
        if linear and not (
            reference.in_degree(source.id) == 1
            and reference.out_degree(source.id) == 1
            and reference.in_degree(target.id) == 1
            and reference.out_degree(target.id) == 1
        ):
            continue
        return edge
    return None


def _external_node_ids(reference: ProcessModel) -> list[str]:
    try:
        root = ET.parse(reference.source).getroot()
    except (OSError, ET.ParseError):
        return []
    external_participants = sorted(
        element.get("id", "")
        for element in root.iter()
        if _local(element.tag) == "participant"
        and element.get("processRef") != reference.id
        and element.get("id")
    )
    if external_participants:
        return external_participants
    processes = [
        element for element in root.iter() if _local(element.tag) == "process"
    ]
    external: list[str] = []
    for process in processes:
        if process.get("id") == reference.id:
            continue
        external.extend(
            element.get("id", "")
            for element in process.iter()
            if _is_node_element(element) and element.get("id")
        )
    return sorted(external)


def _make_candidate(
    kind: str,
    reference: ProcessModel,
    used_nodes: set[str],
    used_edges: set[str],
    used_lane: str | None,
) -> MutationSpec | None:
    names = [node.name for node in reference.nodes.values()]
    labels = _process_label_profile(reference)

    if kind in {"rename_node", "rename_node_synonym"}:
        tasks = _free_tasks(reference, used_nodes, unique_only=True)
        if not tasks:
            tasks = _free_tasks(reference, used_nodes)
        if not tasks:
            return None
        node = tasks[0]
        new_name = (
            _meaning_rename(node.name)
            if kind == "rename_node"
            else _synonym_rename(node.name)
        )
        new_name = _unique_name(new_name, names)
        used_nodes.add(node.id)
        return MutationSpec(kind, {"node_id": node.id, "new_name": new_name})

    if kind == "insert_node":
        edges = [
            edge
            for edge in _free_edges(reference, used_edges)
            if not _is_invisible_id(reference, edge.source)
            and not _is_invisible_id(reference, edge.target)
        ]
        if not edges:
            return None
        edge = edges[0]
        used_edges.add(edge.id)
        new_name = _unique_name(labels["task"], names)
        return MutationSpec(
            kind,
            {
                "edge_id": edge.id,
                "new_name": new_name,
                "new_id": f"Mut_{labels['slug']}_Verification",
            },
        )

    if kind == "delete_node":
        names_count = Counter(node.name for node in reference.nodes.values())
        eligible = [
            node
            for node in _free_tasks(reference, used_nodes, unique_only=True)
            if names_count[node.name] == 1
            and reference.in_degree(node.id) == 1
            and reference.out_degree(node.id) == 1
            and all(
                edge.id not in used_edges
                for edge in reference.in_edges(node.id) + reference.out_edges(node.id)
            )
        ]
        if not eligible:
            return None
        node = eligible[0]
        used_nodes.add(node.id)
        for edge in reference.in_edges(node.id) + reference.out_edges(node.id):
            used_edges.add(edge.id)
        return MutationSpec(
            kind,
            {
                "node_id": node.id,
                "new_flow_id": "Mut_Replacement_Sequence_Flow",
            },
        )

    if kind == "node_type_change":
        tasks = _free_tasks(reference, used_nodes, unique_only=True)
        if not tasks:
            tasks = _free_tasks(reference, used_nodes)
        if not tasks:
            return None
        node = tasks[0]
        used_nodes.add(node.id)
        return MutationSpec(kind, {"node_id": node.id, "new_tag": "userTask"})

    if kind == "marker_change":
        tasks = _free_tasks(reference, used_nodes, unique_only=True)
        if not tasks:
            tasks = _free_tasks(reference, used_nodes)
        if not tasks:
            return None
        node = tasks[0]
        used_nodes.add(node.id)
        return MutationSpec(kind, {"node_id": node.id})

    if kind == "move_lane":
        if used_lane is not None or len(reference.lanes) < 2:
            return None
        tasks = [
            node
            for node in _free_tasks(reference, used_nodes, unique_only=True)
            if node.lane in reference.lanes
        ]
        if not tasks:
            return None
        node = tasks[0]
        target = sorted(lane for lane in reference.lanes if lane != node.lane)[0]
        used_nodes.add(node.id)
        return MutationSpec(
            kind,
            {"node_id": node.id, "target_lane": target, "source_lane": node.lane},
        )

    if kind == "rename_lane":
        if used_lane is not None or not reference.lanes:
            return None
        lane = sorted(reference.lanes)[0]
        new_name = _unique_name(
            _LANE_NEW_NAMES.get(lane, f"{lane} Desk"), reference.lanes
        )
        return MutationSpec(kind, {"lane_name": lane, "new_name": new_name})

    if kind == "gateway_type_change":
        gateways = [
            node
            for node in reference.nodes.values()
            if node.kind == "xor" and node.id not in used_nodes
        ]
        signatures = Counter(
            (reference.in_degree(node.id), reference.out_degree(node.id))
            for node in reference.nodes.values()
            if node.kind == "xor"
        )
        unique = [
            node
            for node in gateways
            if signatures[(reference.in_degree(node.id), reference.out_degree(node.id))] == 1
        ]
        if not unique:
            return None
        node = sorted(unique, key=lambda item: item.id)[0]
        used_nodes.add(node.id)
        return MutationSpec(kind, {"node_id": node.id, "new_tag": "parallelGateway"})

    if kind == "flow_condition_change":
        branching = [
            edge
            for edge in _free_edges(reference, used_edges)
            if reference.out_degree(edge.source) >= 2
        ]
        edges = branching or _free_edges(reference, used_edges)
        if not edges:
            return None
        edge = edges[0]
        used_edges.add(edge.id)
        return MutationSpec(
            kind,
            {"flow_id": edge.id, "condition": labels["condition"]},
        )

    if kind == "insert_flow":
        edges = [
            edge
            for edge in _free_edges(reference, used_edges)
            if edge.source != edge.target
        ]
        if not edges:
            return None
        edge = edges[0]
        used_edges.add(edge.id)
        return MutationSpec(
            kind,
            {
                "source": edge.source,
                "target": edge.target,
                "new_flow_id": "Mut_Duplicate_Sequence_Flow",
            },
        )

    if kind == "data_change":
        existing = {element.name for element in reference.data_elements.values()}
        name = _unique_name(labels["data"], existing)
        return MutationSpec(kind, {"name": name, "new_id": labels["data_id"]})

    if kind == "boundary_change":
        boundaries = sorted(
            (
                node
                for node in reference.nodes.values()
                if node.is_boundary and node.id not in used_nodes
            ),
            key=lambda node: node.id,
        )
        if not boundaries:
            return None
        node = boundaries[0]
        used_nodes.add(node.id)
        return MutationSpec(kind, {"node_id": node.id})

    if kind == "insert_lane":
        name = _unique_name(labels["lane"], reference.lanes)
        return MutationSpec(kind, {"name": name, "new_id": labels["lane_id"]})

    if kind == "delete_lane":
        lane = next(
            (
                name
                for name in sorted(reference.lanes)
                if name.startswith(labels["fixture_lane"])
            ),
            None,
        )
        if lane is None or used_lane is not None:
            return None
        return MutationSpec(kind, {"name": lane})

    if kind == "delete_flow":
        edges = _free_edges(reference, used_edges)
        edges = [
            edge
            for edge in edges
            if edge.source not in used_nodes and edge.target not in used_nodes
        ]
        if not edges:
            return None
        edge = edges[0]
        used_edges.add(edge.id)
        return MutationSpec(kind, {"flow_id": edge.id})

    if kind in {"reorder", "parallelize", "extract_subprocess"}:
        edge = _free_task_edge(
            reference,
            used_nodes,
            used_edges,
            linear=kind in {"reorder", "parallelize", "extract_subprocess"},
        )
        if edge is None:
            return None
        source, target = edge.source, edge.target
        incoming = reference.in_edges(source)
        outgoing = reference.out_edges(target)
        if kind == "reorder" and (
            len(incoming) != 1
            or len(outgoing) != 1
            or incoming[0].source in {source, target}
            or outgoing[0].target in {source, target}
        ):
            return None
        used_nodes.update({source, target})
        used_edges.update(
            {item.id for item in incoming + [edge] + outgoing}
        )
        if kind == "extract_subprocess":
            return MutationSpec(
                kind,
                {"first_id": source, "second_id": target, "edge_id": edge.id},
            )
        return MutationSpec(
            kind,
            {
                "first_id": source,
                "second_id": target,
                "edge_id": edge.id,
                "incoming_id": incoming[0].id if incoming else "",
                "outgoing_id": outgoing[0].id if outgoing else "",
            },
        )

    if kind == "sequentialize":
        for gateway in sorted(reference.nodes.values(), key=lambda node: node.id):
            if gateway.kind != "and":
                continue
            successors = [
                node_id
                for node_id in reference.successors(gateway.id)
                if reference.nodes[node_id].kind == "task"
            ]
            if len(successors) < 2:
                continue
            first, second = sorted(successors[:2])
            if first in used_nodes or second in used_nodes:
                continue
            joins = [
                node
                for node in reference.nodes.values()
                if node.kind == "and"
                and node.id != gateway.id
                and first in reference.predecessors(node.id)
                and second in reference.predecessors(node.id)
            ]
            if not joins:
                continue
            join = sorted(joins, key=lambda node: node.id)[0]
            used_nodes.update({gateway.id, join.id, first, second})
            used_edges.update(
                edge.id
                for edge in reference.edges
                if edge.source in {gateway.id, first, second, join.id}
                or edge.target in {gateway.id, first, second, join.id}
            )
            return MutationSpec(
                kind,
                {
                    "split_id": gateway.id,
                    "join_id": join.id,
                    "first_id": first,
                    "second_id": second,
                },
            )
        return None

    if kind == "inline_subprocess":
        subprocesses = sorted(
            (
                node
                for node in reference.nodes.values()
                if node.kind == "subprocess" and len(node.submodel_node_ids) >= 2
            ),
            key=lambda node: node.id,
        )
        for subprocess in subprocesses:
            child_ids = subprocess.submodel_node_ids[:2]
            if subprocess.id in used_nodes or any(node_id in used_nodes for node_id in child_ids):
                continue
            used_nodes.update({subprocess.id, *child_ids})
            used_edges.update(
                edge.id
                for edge in reference.edges
                if edge.source in child_ids or edge.target in child_ids
            )
            return MutationSpec(
                kind,
                {"subprocess_id": subprocess.id, "child_ids": child_ids},
            )
        return None

    if kind == "message_flow_change":
        sources = sorted(
            node.id for node in reference.nodes.values() if node.kind == "task"
        )
        targets = _external_node_ids(reference)
        if not sources or not targets:
            return None
        source = next((node_id for node_id in sources if node_id not in used_nodes), sources[0])
        target = targets[0]
        used_nodes.add(source)
        return MutationSpec(
            kind,
            {
                "source": source,
                "target": target,
                "new_id": labels["message_id"],
                "name": labels["message"],
            },
        )

    return None


def _is_invisible_id(reference: ProcessModel, node_id: str) -> bool:
    node = reference.nodes.get(node_id)
    return bool(node and "invisible" in node.name.lower())


def plan_mutations(reference: ProcessModel, base_index: int, k_max: int = 4) -> list[MutationSpec]:
    """Choose deterministic, non-conflicting mutations for one base diagram."""
    priority = _BASE_PRIORITIES[base_index % len(_BASE_PRIORITIES)]
    used_nodes: set[str] = set()
    used_edges: set[str] = set()
    used_lane: str | None = None
    selected: list[MutationSpec] = []

    for kind in priority:
        if len(selected) >= k_max:
            break
        spec = _make_candidate(kind, reference, used_nodes, used_edges, used_lane)
        if spec is None:
            continue
        if kind in {"move_lane", "rename_lane"}:
            used_lane = kind
        selected.append(spec)

    if len(selected) < k_max:
        raise GeneratorError(
            f"base can only host {len(selected)} non-conflicting mutations; "
            f"{k_max} requested"
        )
    return selected


_TAXONOMY_MUTATION_PLANS: dict[str, dict[int, tuple[str, ...]]] = {
    "56": {
        1: ("insert_node",),
        2: ("boundary_change", "move_lane"),
        4: ("delete_lane", "parallelize", "extract_subprocess", "message_flow_change"),
    },
    "57": {
        1: ("delete_node",),
        2: ("rename_lane", "insert_lane"),
        4: ("sequentialize", "inline_subprocess", "insert_node", "data_change"),
    },
    "58": {
        1: ("rename_node",),
        2: ("rename_node", "flow_condition_change"),
        4: ("move_lane", "rename_node", "flow_condition_change", "delete_node"),
    },
    "63": {
        1: ("node_type_change",),
        2: ("delete_flow", "insert_flow"),
        4: ("insert_lane", "delete_node", "marker_change", "gateway_type_change"),
    },
    "65": {
        1: ("marker_change",),
        2: ("reorder", "data_change"),
        4: ("boundary_change", "rename_lane", "insert_flow", "delete_flow"),
    },
}


def _plan_taxonomy_mutations(
    reference: ProcessModel, kinds: tuple[str, ...]
) -> list[MutationSpec]:
    used_nodes: set[str] = set()
    used_edges: set[str] = set()
    used_lane: str | None = None
    selected: list[MutationSpec] = []
    for kind in kinds:
        spec = _make_candidate(
            kind, reference, used_nodes, used_edges, used_lane
        )
        if spec is None:
            raise GeneratorError(
                f"base {reference.id!r} cannot host taxonomy mutation {kind!r}"
            )
        selected.append(spec)
        if kind in {"move_lane", "rename_lane", "delete_lane"}:
            used_lane = kind
    return selected


def _write_taxonomy_reference(
    source: Path,
    output: Path,
    fixture_kinds: set[str],
) -> list[str]:
    fixture_records: list[str] = []
    mutator = DiagramMutator(source)
    used_nodes: set[str] = set()
    used_edges: set[str] = set()

    if "sequentialize" in fixture_kinds:
        parallel = _make_candidate(
            "parallelize", mutator.reference, used_nodes, used_edges, None
        )
        if parallel is None:
            raise GeneratorError(f"base {mutator.reference.id!r} has no parallel scaffold target")
        mutator.apply(parallel)
        fixture_records.append("parallel_scaffold")

    if "inline_subprocess" in fixture_kinds:
        extraction = _make_candidate(
            "extract_subprocess",
            mutator.reference,
            used_nodes,
            used_edges,
            None,
        )
        if extraction is None:
            raise GeneratorError(f"base {mutator.reference.id!r} has no subprocess scaffold target")
        mutator.apply(extraction)
        fixture_records.append("subprocess_scaffold")

    if "boundary_change" in fixture_kinds:
        tasks = _free_tasks(mutator.reference, set())
        if not tasks:
            raise GeneratorError(f"base {mutator.reference.id!r} has no boundary attachment target")
        mutator.add_boundary_fixture(tasks[0].id)
        fixture_records.append("boundary_event_scaffold")

    if "delete_lane" in fixture_kinds:
        mutator.add_empty_lane_fixture()
        fixture_records.append("empty_lane_scaffold")

    mutator.finish(output, rewrite_ids=False, salt="")
    return fixture_records


# ---------------------------------------------------------------------------
# XML mutator
# ---------------------------------------------------------------------------
class DiagramMutator:
    """Applies mutation specs to an XML tree and tracks element identity."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.tree = ET.parse(str(path))
        self.root = self.tree.getroot()
        self.process = _main_process(self.root)
        self.reference = load_model(str(path))

        self.node_origin: dict[str, str | None] = {
            node_id: node_id for node_id in self.reference.nodes
        }
        self.lane_origin: dict[str, str | None] = {
            lane: lane for lane in self.reference.lanes
        }
        self._sequence = 0

    # -- lookups ----------------------------------------------------------
    def _nodes(self) -> dict[str, ET.Element]:
        return {
            element.get("id", ""): element
            for element in list(self.process)
            if _is_node_element(element) and element.get("id")
        }

    def _flows(self) -> dict[str, ET.Element]:
        return {
            element.get("id", ""): element
            for element in list(self.process)
            if _local(element.tag) == "sequenceFlow" and element.get("id")
        }

    def _lanes(self) -> dict[str, ET.Element]:
        return {
            element.get("id", ""): element
            for element in self.process.iter()
            if _local(element.tag) == "lane" and element.get("id")
        }

    def _lane_by_name(self, name: str) -> ET.Element | None:
        for element in self._lanes().values():
            if element.get("name", "") == name:
                return element
        return None

    def _shapes(self) -> dict[str, ET.Element]:
        return {
            element.get("bpmnElement", ""): element
            for element in self.root.iter()
            if _local(element.tag) == "BPMNShape" and element.get("bpmnElement")
        }

    def _bounds(self, shape: ET.Element) -> ET.Element | None:
        for child in list(shape):
            if _local(child.tag) == "Bounds":
                return child
        return None

    def _plane(self) -> ET.Element | None:
        for element in self.root.iter():
            if _local(element.tag) == "BPMNPlane":
                return element
        return None

    def _new_id(self, prefix: str) -> str:
        self._sequence += 1
        return f"Mut_{prefix}_{self._sequence}"

    # -- diagram interchange ----------------------------------------------
    #
    # The converted BizAgi exports carry a DI plane, and the parser recovers
    # lanes from shape geometry.  Structural mutations must therefore keep the
    # plane consistent: dangling ``bpmnElement`` references make the file
    # invalid for BPMN tooling, and a moved shape without DI silently falls
    # back to its old lane.  These helpers add or drop the minimal shapes and
    # edges needed to stay consistent.
    def _remove_di(self, element_id: str) -> None:
        for parent in list(self.root.iter()):
            for child in list(parent):
                if (
                    _local(child.tag) in {"BPMNShape", "BPMNEdge"}
                    and child.get("bpmnElement") == element_id
                ):
                    parent.remove(child)

    def _center(self, element_id: str) -> tuple[float, float] | None:
        shape = self._shapes().get(element_id)
        if shape is None:
            return None
        bounds = self._bounds(shape)
        if bounds is None:
            return None
        return (
            float(bounds.get("x", 0)) + float(bounds.get("width", 0)) / 2,
            float(bounds.get("y", 0)) + float(bounds.get("height", 0)) / 2,
        )

    def _add_shape(
        self,
        element_id: str,
        x: float,
        y: float,
        width: float = 100.0,
        height: float = 80.0,
        *,
        shape_attributes: dict[str, str] | None = None,
        insert_before: set[str] | None = None,
    ) -> None:
        plane = self._plane()
        if plane is None:
            return
        attributes = {
            "id": self._new_id("Shape"),
            "bpmnElement": element_id,
        }
        attributes.update(shape_attributes or {})
        shape = ET.Element(
            f"{{{BPMNDI_NS}}}BPMNShape",
            attributes,
        )
        ET.SubElement(
            shape,
            f"{{{DC_NS}}}Bounds",
            {
                "x": f"{x:g}",
                "y": f"{y:g}",
                "width": f"{width:g}",
                "height": f"{height:g}",
            },
        )
        if insert_before:
            indexes = [
                index
                for index, child in enumerate(list(plane))
                if child.get("bpmnElement") in insert_before
            ]
            if indexes:
                plane.insert(min(indexes), shape)
                return
        plane.append(shape)

    def _resize_process_pool_to_lanes(self) -> None:
        lane_bounds = [
            self._bounds(shape)
            for lane_id in self._lanes()
            if (shape := self._shapes().get(lane_id)) is not None
        ]
        lane_bounds = [bounds for bounds in lane_bounds if bounds is not None]
        if not lane_bounds:
            return

        process_id = self.process.get("id")
        participant_ids = {
            element.get("id", "")
            for element in self.root.iter()
            if _local(element.tag) == "participant"
            and element.get("processRef") == process_id
            and element.get("id")
        }
        participant_shape = next(
            (
                self._shapes()[participant_id]
                for participant_id in participant_ids
                if participant_id in self._shapes()
            ),
            None,
        )
        pool_bounds = self._bounds(participant_shape) if participant_shape is not None else None
        if pool_bounds is None:
            raise GeneratorError("cannot size lanes without a participant BPMNShape")

        pool_y = float(pool_bounds.get("y", 0))
        lane_bottom = max(
            float(bounds.get("y", 0)) + float(bounds.get("height", 0))
            for bounds in lane_bounds
        )
        pool_bounds.set("height", f"{max(0.0, lane_bottom - pool_y):g}")

    def _add_lane_shape(self, lane_id: str) -> None:
        existing_lane_bounds = [
            self._bounds(shape)
            for existing_id in self._lanes()
            if existing_id != lane_id
            and (shape := self._shapes().get(existing_id)) is not None
        ]
        existing_lane_bounds = [
            bounds for bounds in existing_lane_bounds if bounds is not None
        ]
        if not existing_lane_bounds:
            raise GeneratorError("cannot place a lane without existing lane geometry")

        x = min(float(bounds.get("x", 0)) for bounds in existing_lane_bounds)
        right = max(
            float(bounds.get("x", 0)) + float(bounds.get("width", 0))
            for bounds in existing_lane_bounds
        )
        y = max(
            float(bounds.get("y", 0)) + float(bounds.get("height", 0))
            for bounds in existing_lane_bounds
        )
        lane_ids = set(self._lanes())
        participant_ids = {
            element.get("id", "")
            for element in self.root.iter()
            if _local(element.tag) == "participant" and element.get("id")
        }
        non_lane_shape_ids = set(self._shapes()) - lane_ids - participant_ids
        self._add_shape(
            lane_id,
            x,
            y,
            right - x,
            90.0,
            shape_attributes={"isHorizontal": "true"},
            insert_before=non_lane_shape_ids,
        )
        self._resize_process_pool_to_lanes()

    def _add_edge(self, flow_id: str, source_id: str, target_id: str) -> None:
        plane = self._plane()
        if plane is None:
            return
        source = self._center(source_id)
        target = self._center(target_id)
        if source is None or target is None:
            return
        edge = ET.SubElement(
            plane,
            f"{{{BPMNDI_NS}}}BPMNEdge",
            {"id": self._new_id("Edge"), "bpmnElement": flow_id},
        )
        for x, y in (source, target):
            ET.SubElement(
                edge, f"{{{DI_NS}}}waypoint", {"x": f"{x:g}", "y": f"{y:g}"}
            )

    # -- mutations --------------------------------------------------------
    def apply(self, spec: MutationSpec) -> dict[str, Any]:
        handler = getattr(self, f"_apply_{spec.kind}")
        return handler(**spec.params)

    def _apply_rename_node(self, node_id: str, new_name: str) -> dict[str, Any]:
        element = self._nodes()[node_id]
        before = element.get("name", "")
        element.set("name", new_name)
        return {"kind": "rename_node", "node_id": node_id, "before": before, "after": new_name}

    def _apply_rename_node_synonym(self, node_id: str, new_name: str) -> dict[str, Any]:
        record = self._apply_rename_node(node_id, new_name)
        record["kind"] = "rename_node_synonym"
        return record

    def _apply_insert_node(
        self, edge_id: str, new_name: str, new_id: str
    ) -> dict[str, Any]:
        flows = self._flows()
        flow = flows[edge_id]
        source = flow.get("sourceRef", "")
        target = flow.get("targetRef", "")
        new_id = self._unique_element_id(new_id)
        node = ET.Element(_q("task"), {"id": new_id, "name": new_name})
        self.process.append(node)
        flow.set("targetRef", new_id)
        new_flow = ET.Element(
            _q("sequenceFlow"),
            {
                "id": self._unique_element_id(f"{new_id}_Flow"),
                "sourceRef": new_id,
                "targetRef": target,
            },
        )
        self.process.append(new_flow)
        self.node_origin[new_id] = None

        # Place the new shape just before its successor and keep the diagram
        # interchange consistent with the two affected sequence flows.
        target_shape = self._shapes().get(target)
        target_bounds = self._bounds(target_shape) if target_shape is not None else None
        if target_bounds is not None:
            x = float(target_bounds.get("x", 0)) - 140.0
            y = float(target_bounds.get("y", 0))
            self._add_shape(new_id, x, y)
        self._remove_di(edge_id)
        self._add_edge(edge_id, source, new_id)
        self._add_edge(new_flow.get("id", ""), new_id, target)
        return {
            "kind": "insert_node",
            "node_id": new_id,
            "name": new_name,
            "after_node": target,
            "edge_id": edge_id,
        }

    def _apply_delete_node(self, node_id: str, new_flow_id: str) -> dict[str, Any]:
        nodes = self._nodes()
        element = nodes[node_id]
        incoming = self.reference.in_edges(node_id)
        outgoing = self.reference.out_edges(node_id)
        source = incoming[0].source
        target = outgoing[0].target
        flows = self._flows()
        for edge in incoming + outgoing:
            flow = flows.get(edge.id)
            if flow is not None:
                self.process.remove(flow)
            self._remove_di(edge.id)
        # Bizagi links data stores to tasks with <association> elements; those
        # references dangle once the task disappears.
        for child in list(self.process):
            if (
                _local(child.tag) == "association"
                and node_id in {child.get("sourceRef"), child.get("targetRef")}
            ):
                self.process.remove(child)
                self._remove_di(child.get("id", ""))
        self.process.remove(element)
        self._remove_di(node_id)
        self.node_origin.pop(node_id, None)
        new_flow_id = self._unique_element_id(new_flow_id)
        self.process.append(
            ET.Element(
                _q("sequenceFlow"),
                {"id": new_flow_id, "sourceRef": source, "targetRef": target},
            )
        )
        self._add_edge(new_flow_id, source, target)
        return {
            "kind": "delete_node",
            "node_id": node_id,
            "name": element.get("name", ""),
            "reconnect": {"source": source, "target": target},
        }

    def _apply_node_type_change(self, node_id: str, new_tag: str) -> dict[str, Any]:
        element = self._nodes()[node_id]
        old_tag = _local(element.tag)
        element.tag = _q(new_tag)
        return {"kind": "node_type_change", "node_id": node_id, "before": old_tag, "after": new_tag}

    def _apply_marker_change(self, node_id: str) -> dict[str, Any]:
        element = self._nodes()[node_id]
        ET.SubElement(element, _q("standardLoopCharacteristics"))
        return {"kind": "marker_change", "node_id": node_id, "marker": "loop"}

    def _apply_gateway_type_change(self, node_id: str, new_tag: str) -> dict[str, Any]:
        element = self._nodes()[node_id]
        old_tag = _local(element.tag)
        element.tag = _q(new_tag)
        return {
            "kind": "gateway_type_change",
            "node_id": node_id,
            "before": old_tag,
            "after": new_tag,
        }

    def _apply_flow_condition_change(self, flow_id: str, condition: str) -> dict[str, Any]:
        flow = self._flows()[flow_id]
        existing = next(
            (child for child in list(flow) if _local(child.tag) == "conditionExpression"),
            None,
        )
        if existing is not None:
            flow.remove(existing)
        expression = ET.SubElement(
            flow,
            _q("conditionExpression"),
            {f"{{{XSI_NS}}}type": "tFormalExpression"},
        )
        expression.text = condition
        return {"kind": "flow_condition_change", "flow_id": flow_id, "condition": condition}

    def _apply_insert_flow(self, source: str, target: str, new_flow_id: str) -> dict[str, Any]:
        new_flow_id = self._unique_element_id(new_flow_id)
        self.process.append(
            ET.Element(
                _q("sequenceFlow"),
                {"id": new_flow_id, "sourceRef": source, "targetRef": target},
            )
        )
        self._add_edge(new_flow_id, source, target)
        return {
            "kind": "insert_flow",
            "flow_id": new_flow_id,
            "source": source,
            "target": target,
        }

    def _apply_data_change(self, name: str, new_id: str) -> dict[str, Any]:
        new_id = self._unique_element_id(new_id)
        element = ET.Element(_q("dataObject"), {"id": new_id, "name": name})
        self.process.append(element)
        return {"kind": "data_change", "data_id": new_id, "name": name}

    def _apply_boundary_change(self, node_id: str) -> dict[str, Any]:
        element = self._nodes()[node_id]
        before = {
            "attached_to": element.get("attachedToRef"),
            "cancel_activity": element.get("cancelActivity", "true").lower() != "false",
        }
        element.set("cancelActivity", "false" if before["cancel_activity"] else "true")
        after = {
            "attached_to": element.get("attachedToRef"),
            "cancel_activity": element.get("cancelActivity", "true").lower() != "false",
        }
        return {
            "kind": "boundary_change",
            "node_id": node_id,
            "before": before,
            "after": after,
        }

    def _lane_set(self) -> ET.Element:
        lane_sets = [
            element for element in self.process.iter() if _local(element.tag) == "laneSet"
        ]
        if lane_sets:
            return lane_sets[0]
        lane_set = ET.SubElement(
            self.process, _q("laneSet"), {"id": self._unique_element_id("Mut_LaneSet")}
        )
        return lane_set

    def _apply_insert_lane(self, name: str, new_id: str) -> dict[str, Any]:
        lane_id = self._unique_element_id(new_id)
        ET.SubElement(self._lane_set(), _q("lane"), {"id": lane_id, "name": name})
        self.lane_origin[name] = None
        self._add_lane_shape(lane_id)
        return {"kind": "insert_lane", "lane_id": lane_id, "name": name}

    def _apply_delete_lane(self, name: str) -> dict[str, Any]:
        lane = self._lane_by_name(name)
        if lane is None:
            raise GeneratorError(f"lane {name!r} not found")
        if any(
            _local(child.tag) == "flowNodeRef" and (child.text or "").strip()
            for child in list(lane)
        ):
            raise GeneratorError(f"lane {name!r} is not empty")
        lane_id = lane.get("id", "")
        for parent in self.root.iter():
            if lane in list(parent):
                parent.remove(lane)
                break
        self._remove_di(lane_id)
        self._resize_process_pool_to_lanes()
        self.lane_origin.pop(name, None)
        return {"kind": "delete_lane", "lane_id": lane_id, "name": name}

    def _apply_delete_flow(self, flow_id: str) -> dict[str, Any]:
        flow = self._flows().get(flow_id)
        if flow is None:
            raise GeneratorError(f"sequence flow {flow_id!r} not found")
        source, target = flow.get("sourceRef", ""), flow.get("targetRef", "")
        self.process.remove(flow)
        self._remove_di(flow_id)
        return {
            "kind": "delete_flow",
            "flow_id": flow_id,
            "source": source,
            "target": target,
        }

    def _add_sequence_flow(self, flow_id: str, source: str, target: str) -> str:
        flow_id = self._unique_element_id(flow_id)
        self.process.append(
            ET.Element(
                _q("sequenceFlow"),
                {"id": flow_id, "sourceRef": source, "targetRef": target},
            )
        )
        self._add_edge(flow_id, source, target)
        return flow_id

    def _apply_reorder(
        self,
        first_id: str,
        second_id: str,
        edge_id: str,
        incoming_id: str,
        outgoing_id: str,
    ) -> dict[str, Any]:
        flows = self._flows()
        if not all(flow_id in flows for flow_id in (edge_id, incoming_id, outgoing_id)):
            raise GeneratorError("reorder target no longer has a linear task segment")
        before = {"first_id": first_id, "second_id": second_id}
        incoming = flows[incoming_id]
        middle = flows[edge_id]
        outgoing = flows[outgoing_id]
        incoming.set("targetRef", second_id)
        middle.set("sourceRef", second_id)
        middle.set("targetRef", first_id)
        outgoing.set("sourceRef", first_id)
        for flow_id in (incoming_id, edge_id, outgoing_id):
            self._remove_di(flow_id)
            flow = flows[flow_id]
            self._add_edge(
                flow_id, flow.get("sourceRef", ""), flow.get("targetRef", "")
            )
        return {"kind": "reorder", **before}

    def _apply_parallelize(
        self,
        first_id: str,
        second_id: str,
        edge_id: str,
        incoming_id: str,
        outgoing_id: str,
    ) -> dict[str, Any]:
        flows = self._flows()
        if not all(flow_id in flows for flow_id in (edge_id, incoming_id, outgoing_id)):
            raise GeneratorError("parallelize target no longer has a linear task segment")
        first_shape = self._shapes().get(first_id)
        second_shape = self._shapes().get(second_id)
        first_bounds = self._bounds(first_shape) if first_shape is not None else None
        second_bounds = self._bounds(second_shape) if second_shape is not None else None
        if first_bounds is None or second_bounds is None:
            raise GeneratorError("parallelize target has no BPMN DI shape")
        first_x = float(first_bounds.get("x", 0))
        first_y = float(first_bounds.get("y", 0))
        first_width = float(first_bounds.get("width", 0))
        first_height = float(first_bounds.get("height", 0))
        second_x = float(second_bounds.get("x", 0))
        second_y = float(second_bounds.get("y", 0))
        second_width = float(second_bounds.get("width", 0))
        second_height = float(second_bounds.get("height", 0))
        labels = _process_label_profile(self.reference)
        split_id = self._unique_element_id("Mut_Parallel_Split")
        join_id = self._unique_element_id("Mut_Parallel_Join")
        split = ET.Element(
            _q("parallelGateway"),
            {"id": split_id, "name": labels["split"]},
        )
        join = ET.Element(
            _q("parallelGateway"),
            {"id": join_id, "name": labels["join"]},
        )
        self.process.append(split)
        self.process.append(join)
        self.node_origin[split_id] = None
        self.node_origin[join_id] = None
        center_y = (
            first_y
            + first_height / 2
            + second_y
            + second_height / 2
        ) / 2
        self._add_shape(
            split_id,
            min(first_x, second_x) - 60,
            center_y - 20,
            40,
            40,
        )
        self._add_shape(
            join_id,
            max(first_x + first_width, second_x + second_width) + 20,
            center_y - 20,
            40,
            40,
        )

        flows[incoming_id].set("targetRef", split_id)
        flows[edge_id].set("targetRef", join_id)
        flows[outgoing_id].set("sourceRef", join_id)
        for flow_id in (incoming_id, edge_id, outgoing_id):
            self._remove_di(flow_id)
        new_flows = (
            self._add_sequence_flow(f"{split_id}_to_{first_id}", split_id, first_id),
            self._add_sequence_flow(f"{split_id}_to_{second_id}", split_id, second_id),
            self._add_sequence_flow(f"{second_id}_to_{join_id}", second_id, join_id),
        )
        for flow_id in (incoming_id, edge_id, outgoing_id):
            flow = self._flows()[flow_id]
            self._add_edge(
                flow_id, flow.get("sourceRef", ""), flow.get("targetRef", "")
            )
        return {
            "kind": "parallelize",
            "first_id": first_id,
            "second_id": second_id,
            "split_id": split_id,
            "join_id": join_id,
            "added_flows": list(new_flows),
        }

    def _apply_sequentialize(
        self, split_id: str, join_id: str, first_id: str, second_id: str
    ) -> dict[str, Any]:
        flows = self._flows()
        incoming = [
            flow for flow in flows.values() if flow.get("targetRef") == split_id
        ]
        outgoing = [
            flow for flow in flows.values() if flow.get("sourceRef") == join_id
        ]
        if len(incoming) != 1 or len(outgoing) != 1:
            raise GeneratorError("parallel scaffold is not a single-entry/single-exit region")
        incoming_flow, outgoing_flow = incoming[0], outgoing[0]
        for flow in list(flows.values()):
            if flow in {incoming_flow, outgoing_flow}:
                continue
            if split_id in {flow.get("sourceRef"), flow.get("targetRef")} or join_id in {
                flow.get("sourceRef"),
                flow.get("targetRef"),
            }:
                self.process.remove(flow)
                self._remove_di(flow.get("id", ""))
        incoming_flow.set("targetRef", first_id)
        outgoing_flow.set("sourceRef", second_id)
        self._remove_di(incoming_flow.get("id", ""))
        self._remove_di(outgoing_flow.get("id", ""))
        self._add_edge(
            incoming_flow.get("id", ""),
            incoming_flow.get("sourceRef", ""),
            first_id,
        )
        self._add_edge(
            outgoing_flow.get("id", ""),
            second_id,
            outgoing_flow.get("targetRef", ""),
        )
        self._add_sequence_flow(
            "Mut_Sequential_Flow", first_id, second_id
        )
        for node_id in (split_id, join_id):
            node = self._nodes().get(node_id)
            if node is not None:
                self.process.remove(node)
            self._remove_di(node_id)
            self.node_origin.pop(node_id, None)
        return {
            "kind": "sequentialize",
            "split_id": split_id,
            "join_id": join_id,
            "first_id": first_id,
            "second_id": second_id,
        }

    def _apply_extract_subprocess(
        self, first_id: str, second_id: str, edge_id: str
    ) -> dict[str, Any]:
        nodes = self._nodes()
        if first_id not in nodes or second_id not in nodes or edge_id not in self._flows():
            raise GeneratorError("extract target no longer has a linear task segment")
        subprocess_id = self._unique_element_id("Mut_Subprocess")
        labels = _process_label_profile(self.reference)
        subprocess = ET.Element(
            _q("subProcess"),
            {"id": subprocess_id, "name": labels["subprocess"]},
        )
        first, second = nodes[first_id], nodes[second_id]
        self.process.remove(first)
        self.process.remove(second)
        subprocess.extend((first, second))
        self.process.append(subprocess)
        self.node_origin[subprocess_id] = None
        child_bounds = [
            self._bounds(shape)
            for node_id in (first_id, second_id)
            if (shape := self._shapes().get(node_id)) is not None
        ]
        child_bounds = [bounds for bounds in child_bounds if bounds is not None]
        if len(child_bounds) != 2:
            raise GeneratorError("extract target has no BPMN DI shapes")
        left = min(float(bounds.get("x", 0)) for bounds in child_bounds)
        top = min(float(bounds.get("y", 0)) for bounds in child_bounds)
        right = max(
            float(bounds.get("x", 0)) + float(bounds.get("width", 0))
            for bounds in child_bounds
        )
        bottom = max(
            float(bounds.get("y", 0)) + float(bounds.get("height", 0))
            for bounds in child_bounds
        )
        self._add_shape(
            subprocess_id,
            left - 24,
            top - 42,
            right - left + 48,
            bottom - top + 66,
            shape_attributes={"isExpanded": "true"},
            insert_before={first_id, second_id},
        )
        return {
            "kind": "extract_subprocess",
            "subprocess_id": subprocess_id,
            "task_ids": [first_id, second_id],
        }

    def _apply_inline_subprocess(
        self, subprocess_id: str, child_ids: list[str]
    ) -> dict[str, Any]:
        subprocess = next(
            (
                node
                for node in self.process.iter()
                if node.get("id") == subprocess_id
                and _local(node.tag) == "subProcess"
            ),
            None,
        )
        if subprocess is None:
            raise GeneratorError(f"subprocess {subprocess_id!r} not found")
        children_by_id = {
            child.get("id"): child
            for child in list(subprocess)
            if _is_node_element(child) and child.get("id")
        }
        if any(node_id not in children_by_id for node_id in child_ids):
            raise GeneratorError("inline target tasks are no longer inside the subprocess")
        parent = next(
            (element for element in self.root.iter() if subprocess in list(element)),
            None,
        )
        if parent is None:
            raise GeneratorError("subprocess has no BPMN parent")
        parent.remove(subprocess)
        for node_id in child_ids:
            child = children_by_id[node_id]
            subprocess.remove(child)
            self.process.append(child)
        self._remove_di(subprocess_id)
        self.node_origin.pop(subprocess_id, None)
        return {
            "kind": "inline_subprocess",
            "subprocess_id": subprocess_id,
            "task_ids": list(child_ids),
        }

    def _apply_message_flow_change(
        self, source: str, target: str, new_id: str, name: str
    ) -> dict[str, Any]:
        collaboration = next(
            (
                element
                for element in self.root.iter()
                if _local(element.tag) == "collaboration"
            ),
            None,
        )
        if collaboration is None:
            raise GeneratorError("diagram has no collaboration for a message flow")
        flow_id = self._unique_element_id(new_id)
        ET.SubElement(
            collaboration,
            _q("messageFlow"),
            {"id": flow_id, "sourceRef": source, "targetRef": target, "name": name},
        )
        return {
            "kind": "message_flow_change",
            "flow_id": flow_id,
            "source": source,
            "target": target,
            "name": name,
        }

    def add_boundary_fixture(self, attached_to: str) -> str:
        labels = _process_label_profile(self.reference)
        boundary_id = self._unique_element_id(labels["boundary_id"])
        boundary = ET.SubElement(
            self.process,
            _q("boundaryEvent"),
            {
                "id": boundary_id,
                "name": labels["boundary"],
                "attachedToRef": attached_to,
                "cancelActivity": "true",
            },
        )
        ET.SubElement(boundary, _q("timerEventDefinition"))
        self.node_origin[boundary_id] = None
        attached_shape = self._shapes().get(attached_to)
        attached_bounds = (
            self._bounds(attached_shape) if attached_shape is not None else None
        )
        if attached_bounds is None:
            raise GeneratorError("boundary fixture target has no BPMN DI shape")
        x = float(attached_bounds.get("x", 0))
        y = float(attached_bounds.get("y", 0))
        width = float(attached_bounds.get("width", 0))
        height = float(attached_bounds.get("height", 0))
        self._add_shape(
            boundary_id,
            x + width - 18,
            y + height - 18,
            36,
            36,
        )
        for lane in self._lanes().values():
            if any(
                _local(child.tag) == "flowNodeRef"
                and (child.text or "").strip() == attached_to
                for child in list(lane)
            ):
                ET.SubElement(lane, _q("flowNodeRef")).text = boundary_id
                break
        return boundary_id

    def add_empty_lane_fixture(self) -> str:
        labels = _process_label_profile(self.reference)
        name = _unique_name(labels["fixture_lane"], self.reference.lanes)
        lane_id = self._unique_element_id(labels["fixture_lane_id"])
        ET.SubElement(self._lane_set(), _q("lane"), {"id": lane_id, "name": name})
        self.lane_origin[name] = None
        self._add_lane_shape(lane_id)
        return name

    def _apply_rename_lane(self, lane_name: str, new_name: str) -> dict[str, Any]:
        lane = self._lane_by_name(lane_name)
        if lane is None:
            raise GeneratorError(f"lane {lane_name!r} not found")
        lane.set("name", new_name)
        origin = self.lane_origin.pop(lane_name, lane_name)
        self.lane_origin[new_name] = origin
        return {"kind": "rename_lane", "before": lane_name, "after": new_name}

    def _apply_move_lane(
        self, node_id: str, target_lane: str, source_lane: str
    ) -> dict[str, Any]:
        # Prefer explicit flowNodeRef membership when the document has it.
        target_element = self._lane_by_name(target_lane)
        source_element = self._lane_by_name(source_lane)
        moved_ref = False
        if source_element is not None and target_element is not None:
            for child in list(source_element):
                if _local(child.tag) == "flowNodeRef" and (child.text or "").strip() == node_id:
                    source_element.remove(child)
                    ET.SubElement(target_element, _q("flowNodeRef")).text = node_id
                    moved_ref = True

        # BizAgi's converted diagrams use DI geometry instead of flowNodeRef.
        shapes = self._shapes()
        lane_id = target_element.get("id", "") if target_element is not None else ""
        lane_shape = shapes.get(lane_id)
        node_shape = shapes.get(node_id)
        if lane_shape is not None and node_shape is not None:
            lane_bounds = self._bounds(lane_shape)
            node_bounds = self._bounds(node_shape)
            if lane_bounds is not None and node_bounds is not None:
                lane_y = float(lane_bounds.get("y", 0))
                lane_height = float(lane_bounds.get("height", 0))
                node_height = float(node_bounds.get("height", 0))
                node_bounds.set("y", str(lane_y + max(0.0, (lane_height - node_height) / 2)))
                moved_ref = True

        if not moved_ref:
            raise GeneratorError(f"could not move {node_id!r} into lane {target_lane!r}")
        return {
            "kind": "move_lane",
            "node_id": node_id,
            "before": source_lane,
            "after": target_lane,
        }

    # -- IDs and serialization -------------------------------------------
    def _unique_element_id(self, candidate: str) -> str:
        taken = {element.get("id") for element in self.root.iter() if element.get("id")}
        value = candidate
        index = 2
        while value in taken:
            value = f"{candidate}_{index}"
            index += 1
        return value

    def _rewrite_ids(self, salt: str) -> dict[str, str]:
        elements = [element for element in self.root.iter() if element.get("id")]
        mapping: dict[str, str] = {}
        for element in elements:
            old = element.get("id", "")
            digest = hashlib.sha1(f"{salt}:{old}".encode("utf-8")).hexdigest()[:16]
            mapping[old] = f"Id_{digest}"

        # Rewrite references first, while the old->new map is still complete.
        # Any ``*Ref``/``*Refs`` attribute or text node can carry an ID (for
        # example ``dataInputRefs``), so match by suffix rather than by an
        # exhaustive list that Bizagi extensions could outgrow.
        for element in self.root.iter():
            for attribute, value in list(element.attrib.items()):
                if (
                    attribute in _IDREF_ATTRIBUTES or attribute.endswith("Ref")
                ) and value in mapping:
                    element.set(attribute, mapping[value])
            name = _local(element.tag)
            if element.text and (
                name in _IDREF_TEXT_TAGS
                or name.endswith("Ref")
                or name.endswith("Refs")
            ):
                text = element.text.strip()
                if text in mapping:
                    element.text = mapping[text]
        for element in elements:
            old = element.get("id", "")
            element.set("id", mapping[old])

        self.node_origin = {
            mapping.get(current, current): origin
            for current, origin in self.node_origin.items()
        }
        return mapping

    def finish(self, output: str | Path, *, rewrite_ids: bool, salt: str) -> dict[str, Any]:
        _sync_io(self.process)
        id_map: dict[str, str] = {}
        if rewrite_ids:
            id_map = self._rewrite_ids(salt)
        self.tree.write(str(output), encoding="utf-8", xml_declaration=True)
        variant = load_model(str(output))
        node_map = {
            variant_id: origin
            for variant_id, origin in self.node_origin.items()
            if origin is not None
        }
        lane_map = {
            lane: origin
            for lane, origin in self.lane_origin.items()
            if origin is not None
        }
        return {
            "variant_model": variant,
            "node_map": node_map,
            "lane_map": lane_map,
            "id_map": id_map,
        }


# ---------------------------------------------------------------------------
# Ground truth
# ---------------------------------------------------------------------------
def _node_payload(model: ProcessModel, node_id: str) -> dict[str, Any]:
    node = model.nodes[node_id]
    return {
        "id": node.id,
        "name": node.display_name,
        "kind": node.kind,
        "task_type": node.task_type,
        "event_definition": node.event_definition,
        "marker": node.marker,
        "lane": node.lane,
        "pool": node.pool,
    }


def _flow_payload(model: ProcessModel, edge) -> dict[str, Any]:
    return {
        "source": model.nodes[edge.source].display_name,
        "target": model.nodes[edge.target].display_name,
        "source_id": edge.source,
        "target_id": edge.target,
        "condition": edge.condition,
        "is_default": edge.is_default,
    }


def _envelope(
    change_type: str,
    before: dict[str, Any] | None,
    after: dict[str, Any] | None,
    detail: str,
    *,
    label: str | None = None,
    subtype: str | None = None,
    is_synonym: bool | None = None,
    score: float | None = None,
) -> dict[str, Any]:
    category = _CATEGORY_OF[change_type]
    change: dict[str, Any] = {
        "type": change_type,
        "legacy_type": _LEGACY_TYPES.get(change_type, change_type),
        "category": category,
        "category_name": _CATEGORY_NAMES[category],
        "element": _ELEMENT_OF[change_type],
        "before": before,
        "after": after,
        "detail": detail,
        "confidence": "high",
        "needs_review": False,
    }
    if label is not None:
        change["label"] = label
    if subtype is not None:
        change["subtype"] = subtype
    if is_synonym is not None:
        change["is_synonym"] = is_synonym
    if score is not None:
        change["score"] = round(score, 3)
    record = {
        "schema_version": "change-v1",
        "change": change,
        "evidence": {
            "alignment": [],
            "structural_context": [],
            "observations": [
                {
                    "source": "operation",
                    "description": detail,
                    "value": {"before": before, "after": after},
                }
            ],
        },
    }
    validate_change_record(record)
    return record


def _rename_subtype(reference_name: str, variant_name: str) -> tuple[str, float]:
    score, _ = label_similarity(reference_name, variant_name)
    subtype = "synonym" if score >= 0.72 else "meaning_changed"
    return subtype, score


def build_ground_truth(
    reference: ProcessModel,
    variant: ProcessModel,
    node_map: dict[str, str],
    lane_map: dict[str, str],
    *,
    mutations: Iterable[dict[str, Any]] = (),
    id_map: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Derive the ideal change set from lineage and the injected edit script."""
    records: list[dict[str, Any]] = []
    matched_a = set(node_map.values())
    matched_b = set(node_map)

    # Category 1 — steps, node types, markers.
    for node_id in sorted(reference.nodes):
        if node_id not in matched_a:
            node = reference.nodes[node_id]
            records.append(
                _envelope(
                    "DELETE_NODE",
                    _node_payload(reference, node_id),
                    None,
                    f"removed {node.kind}: {node.display_name}",
                    label="unmatched",
                )
            )

    for node_id in sorted(variant.nodes):
        if node_id not in matched_b:
            node = variant.nodes[node_id]
            records.append(
                _envelope(
                    "INSERT_NODE",
                    None,
                    _node_payload(variant, node_id),
                    f"added {node.kind}: {node.display_name}",
                    label="unmatched",
                )
            )

    for variant_id, reference_id in sorted(node_map.items(), key=lambda item: item[1]):
        before = reference.nodes[reference_id]
        after = variant.nodes[variant_id]

        if normalize_label(before.name) != normalize_label(after.name) and (
            before.name.strip() or after.name.strip()
        ):
            subtype, score = _rename_subtype(before.name, after.name)
            records.append(
                _envelope(
                    "RENAME_NODE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f'"{before.display_name}" -> "{after.display_name}" ({subtype})',
                    label=subtype,
                    subtype=subtype,
                    is_synonym=subtype == "synonym",
                    score=score,
                )
            )

        if before.is_gateway and after.is_gateway and before.kind != after.kind:
            records.append(
                _envelope(
                    "GATEWAY_TYPE_CHANGE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f"{before.kind.upper()} -> {after.kind.upper()}",
                )
            )
        elif before.family != after.family:
            records.append(
                _envelope(
                    "NODE_TYPE_CHANGE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f"{before.kind} -> {after.kind}",
                )
            )
        elif (
            before.family == "task"
            and after.family == "task"
            and before.task_type != after.task_type
            and (before.task_type != "abstract" or after.task_type != "abstract")
        ):
            records.append(
                _envelope(
                    "NODE_TYPE_CHANGE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f"{before.task_type} task -> {after.task_type} task",
                )
            )
        elif (
            before.family == "event"
            and after.family == "event"
            and (
                before.event_definition != after.event_definition
                or before.kind != after.kind
            )
        ):
            records.append(
                _envelope(
                    "NODE_TYPE_CHANGE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f"{before.event_definition} {before.kind} -> "
                    f"{after.event_definition} {after.kind}",
                )
            )

        if before.marker != after.marker:
            records.append(
                _envelope(
                    "MARKER_CHANGE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f'marker: "{before.marker}" -> "{after.marker}"',
                )
            )

        if (before.is_boundary or after.is_boundary) and (
            before.attached_to != after.attached_to
            or before.cancel_activity != after.cancel_activity
            or before.event_definition != after.event_definition
        ):
            records.append(
                _envelope(
                    "BOUNDARY_CHANGE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f'attached: "{before.attached_to}" -> "{after.attached_to}", '
                    f"interrupting: {before.cancel_activity} -> {after.cancel_activity}",
                )
            )

        canonical_lane = lane_map.get(after.lane, after.lane)
        if before.lane != canonical_lane:
            records.append(
                _envelope(
                    "MOVE_LANE",
                    _node_payload(reference, reference_id),
                    _node_payload(variant, variant_id),
                    f'{before.display_name}: "{before.lane or "(unassigned)"}" -> '
                    f'"{after.lane or "(unassigned)"}"',
                )
            )

    # Category 2 — lane renames and lane insert/delete.
    for variant_lane, reference_lane in sorted(lane_map.items()):
        if reference_lane != variant_lane:
            records.append(
                _envelope(
                    "RENAME_LANE",
                    {"name": reference_lane},
                    {"name": variant_lane},
                    f'"{reference_lane}" -> "{variant_lane}"',
                )
            )
    reference_lane_origins = {
        origin for origin in lane_map.values() if origin is not None
    }
    for variant_lane in sorted(set(variant.lanes) - set(lane_map)):
        records.append(
            _envelope(
                "INSERT_LANE",
                None,
                {"name": variant_lane},
                f'lane added: "{variant_lane}"',
            )
        )
    for reference_lane in sorted(set(reference.lanes) - reference_lane_origins):
        records.append(
            _envelope(
                "DELETE_LANE",
                {"name": reference_lane},
                None,
                f'lane removed: "{reference_lane}"',
            )
        )

    # Category 3 — flows between matched nodes.  The detector reports flows to
    # inserted nodes (both endpoints exist in the variant) but suppresses flows
    # incident to deleted reference nodes, because those edges have no matched
    # source/target pair.  Mirror that asymmetry here.
    reference_edges = Counter(
        (edge.source, edge.target)
        for edge in reference.edges
        if edge.source in matched_a and edge.target in matched_a
    )
    variant_edges = Counter(
        (node_map.get(edge.source, edge.source), node_map.get(edge.target, edge.target))
        for edge in variant.edges
    )
    reference_by_pair = {
        (edge.source, edge.target): edge
        for edge in reference.edges
        if edge.source in matched_a and edge.target in matched_a
    }
    variant_by_pair = {
        (node_map.get(edge.source, edge.source), node_map.get(edge.target, edge.target)): edge
        for edge in variant.edges
    }

    for (source, target), count in sorted((reference_edges - variant_edges).items()):
        edge = reference_by_pair[(source, target)]
        records.append(
            _envelope(
                "DELETE_FLOW",
                _flow_payload(reference, edge),
                None,
                f'flow removed from "{reference.nodes[source].display_name}" to '
                f'"{reference.nodes[target].display_name}" ({count}x)',
                label="unmatched",
            )
        )
    for (source, target), count in sorted((variant_edges - reference_edges).items()):
        edge = variant_by_pair[(source, target)]
        records.append(
            _envelope(
                "INSERT_FLOW",
                None,
                _flow_payload(variant, edge),
                f'flow added from "{variant.nodes[edge.source].display_name}" to '
                f'"{variant.nodes[edge.target].display_name}" ({count}x)',
                label="unmatched",
            )
        )
    for pair in sorted(set(reference_by_pair) & set(variant_by_pair)):
        reference_edge = reference_by_pair[pair]
        variant_edge = variant_by_pair[pair]
        if (
            reference_edge.condition != variant_edge.condition
            or reference_edge.is_default != variant_edge.is_default
        ):
            records.append(
                _envelope(
                    "FLOW_CONDITION_CHANGE",
                    _flow_payload(reference, reference_edge),
                    _flow_payload(variant, variant_edge),
                    f'condition: "{reference_edge.condition}" -> '
                    f'"{variant_edge.condition}"',
                )
            )

    # Category 5 — message flows and data elements.
    reference_messages = {
        (flow.source, flow.target): flow for flow in reference.message_flows
    }
    variant_messages = {
        (node_map.get(flow.source, flow.source), node_map.get(flow.target, flow.target)): flow
        for flow in variant.message_flows
    }
    for pair, flow in sorted(variant_messages.items()):
        if pair not in reference_messages:
            records.append(
                _envelope(
                    "MESSAGE_FLOW_CHANGE",
                    None,
                    {"source": pair[0], "target": pair[1], "name": flow.name},
                    f'message flow added: "{flow.name or "unnamed message"}"',
                )
            )
    for pair, flow in sorted(reference_messages.items()):
        if pair not in variant_messages:
            records.append(
                _envelope(
                    "MESSAGE_FLOW_CHANGE",
                    {"source": pair[0], "target": pair[1], "name": flow.name},
                    None,
                    f'message flow removed: "{flow.name or "unnamed message"}"',
                )
            )

    reference_data = {
        element.name: element
        for element in reference.data_elements.values()
        if element.name
    }
    variant_data = {
        element.name: element
        for element in variant.data_elements.values()
        if element.name
    }
    for name in sorted(set(variant_data) - set(reference_data)):
        element = variant_data[name]
        records.append(
            _envelope(
                "DATA_CHANGE",
                None,
                element.to_dict(),
                f'{element.kind.replace("_", " ")} added: "{element.name}"',
            )
        )
    for name in sorted(set(reference_data) - set(variant_data)):
        element = reference_data[name]
        records.append(
            _envelope(
                "DATA_CHANGE",
                element.to_dict(),
                None,
                f'{element.kind.replace("_", " ")} removed: "{element.name}"',
            )
        )

    inverse_node_map = {
        reference_id: variant_id for variant_id, reference_id in node_map.items()
    }
    id_map = id_map or {}
    for mutation in mutations:
        kind = mutation["kind"]
        if kind == "reorder":
            first_ref = mutation["first_id"]
            second_ref = mutation["second_id"]
            first_var = inverse_node_map[first_ref]
            second_var = inverse_node_map[second_ref]
            records.append(
                _envelope(
                    "REORDER",
                    {
                        "first": reference.nodes[first_ref].display_name,
                        "second": reference.nodes[second_ref].display_name,
                        "first_id": first_ref,
                        "second_id": second_ref,
                    },
                    {
                        "first": variant.nodes[second_var].display_name,
                        "second": variant.nodes[first_var].display_name,
                        "first_id": second_var,
                        "second_id": first_var,
                    },
                    f'execution order swapped between "{reference.nodes[first_ref].display_name}" '
                    f'and "{reference.nodes[second_ref].display_name}"',
                )
            )
        elif kind in {"parallelize", "sequentialize"}:
            first_ref = mutation["first_id"]
            second_ref = mutation["second_id"]
            first_var = inverse_node_map[first_ref]
            second_var = inverse_node_map[second_ref]
            change_type = kind.upper()
            records.append(
                _envelope(
                    change_type,
                    {
                        "nodes": [
                            reference.nodes[first_ref].display_name,
                            reference.nodes[second_ref].display_name,
                        ],
                        "node_ids": [first_ref, second_ref],
                    },
                    {
                        "nodes": [
                            variant.nodes[first_var].display_name,
                            variant.nodes[second_var].display_name,
                        ],
                        "node_ids": [first_var, second_var],
                    },
                    f'"{reference.nodes[first_ref].display_name}" and '
                    f'"{reference.nodes[second_ref].display_name}" {kind}d',
                )
            )
        elif kind == "extract_subprocess":
            task_ids = mutation["task_ids"]
            subprocess_id = id_map.get(mutation["subprocess_id"], mutation["subprocess_id"])
            records.append(
                _envelope(
                    "EXTRACT_SUBPROCESS",
                    {
                        "tasks": [reference.nodes[node_id].display_name for node_id in task_ids],
                        "task_ids": task_ids,
                    },
                    {
                        "subprocess": variant.nodes[subprocess_id].display_name,
                        "subprocess_id": subprocess_id,
                    },
                    f'elements {[reference.nodes[node_id].display_name for node_id in task_ids]} '
                    f'extracted into sub-process "{variant.nodes[subprocess_id].display_name}"',
                )
            )
        elif kind == "inline_subprocess":
            subprocess_id = mutation["subprocess_id"]
            task_ids = [id_map.get(node_id, node_id) for node_id in mutation["task_ids"]]
            records.append(
                _envelope(
                    "INLINE_SUBPROCESS",
                    {
                        "subprocess": reference.nodes[subprocess_id].display_name,
                        "subprocess_id": subprocess_id,
                    },
                    {
                        "tasks": [variant.nodes[node_id].display_name for node_id in task_ids],
                        "task_ids": task_ids,
                    },
                    f'sub-process "{reference.nodes[subprocess_id].display_name}" inlined',
                )
            )

    records.sort(
        key=lambda record: (
            record["change"]["category"],
            record["change"]["type"],
            str(record["change"].get("before") or record["change"].get("after")),
        )
    )
    return records


# ---------------------------------------------------------------------------
# Dataset builder
# ---------------------------------------------------------------------------
def _relative(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _display_path(path: Path) -> str:
    """Prefer a repository-relative path so committed manifests stay portable."""
    resolved = path.resolve()
    repo = Path(__file__).resolve().parent.parent
    try:
        return resolved.relative_to(repo).as_posix()
    except ValueError:
        return str(resolved)


def generate_dataset(
    dataset_dir: str | Path,
    out_dir: str | Path,
    *,
    bases: Iterable[str] = DEFAULT_BASES,
    k_values: Iterable[int] = K_VALUES,
    policies: Iterable[str] = ID_POLICIES,
    seed: str = "bpmndiff",
) -> dict[str, Any]:
    dataset = Path(dataset_dir)
    output = Path(out_dir)
    output.mkdir(parents=True, exist_ok=True)

    manifest: dict[str, Any] = {
        "schema": "bpmndiff-synthetic-v1",
        "seed": seed,
        "base_dataset": _display_path(dataset),
        "bases": [],
    }

    for fallback_index, base_id in enumerate(bases):
        base_index = (
            DEFAULT_BASES.index(base_id) if base_id in DEFAULT_BASES else fallback_index
        )
        source = dataset / f"{base_id}.bpmn"
        if not source.is_file():
            candidates = sorted(dataset.glob(f"{base_id}*.bpmn"))
            if not candidates:
                raise GeneratorError(f"base diagram {base_id!r} not found in {dataset}")
            source = candidates[0]

        reference = load_model(str(source))
        specs = plan_mutations(reference, base_index, k_max=max(k_values))
        base_output = output / base_id
        base_output.mkdir(parents=True, exist_ok=True)
        reference_copy = base_output / "reference.bpmn"
        shutil.copyfile(source, reference_copy)

        base_entry: dict[str, Any] = {
            "base_id": base_id,
            "source": _display_path(source),
            "reference": _relative(reference_copy, output),
            "reference_model": {
                "name": reference.name,
                "nodes": len(reference.nodes),
                "edges": len(reference.edges),
                "lanes": list(reference.lanes),
            },
            "variants": [],
        }

        for k in k_values:
            selected = specs[:k]
            for policy in policies:
                mutator = DiagramMutator(source)
                mutation_records = [mutator.apply(spec) for spec in selected]
                variant_name = f"k{k}_{policy}"
                variant_path = base_output / f"{variant_name}.bpmn"
                salt = f"{seed}:{base_id}:{variant_name}"
                result = mutator.finish(
                    variant_path,
                    rewrite_ids=policy == "newids",
                    salt=salt,
                )
                variant_model = result["variant_model"]
                node_map = result["node_map"]
                lane_map = result["lane_map"]
                ground_truth = build_ground_truth(
                    reference, variant_model, node_map, lane_map
                )
                gt_path = base_output / f"{variant_name}.groundtruth.json"
                gt_path.write_text(
                    json.dumps(
                        {
                            "schema_version": "change-v1",
                            "dataset": "bpmndiff-synthetic-v1",
                            "base_id": base_id,
                            "variant": variant_name,
                            "k": k,
                            "id_policy": policy,
                            "mutations": mutation_records,
                            "operations": ground_truth,
                        },
                        indent=2,
                        ensure_ascii=False,
                    )
                    + "\n",
                    encoding="utf-8",
                )

                base_entry["variants"].append(
                    {
                        "variant": variant_name,
                        "k": k,
                        "id_policy": policy,
                        "path": _relative(variant_path, output),
                        "ground_truth": _relative(gt_path, output),
                        "mutations": [record["kind"] for record in mutation_records],
                        "node_map": node_map,
                        "lane_map": lane_map,
                        "counts": {
                            "operations": len(ground_truth),
                            "nodes": len(variant_model.nodes),
                            "edges": len(variant_model.edges),
                        },
                    }
                )

        manifest["bases"].append(base_entry)

    manifest_path = output / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return manifest


def generate_taxonomy_dataset(
    dataset_dir: str | Path,
    out_dir: str | Path,
    *,
    bases: Iterable[str] = DEFAULT_BASES,
    k_values: Iterable[int] = K_VALUES,
    policies: Iterable[str] = ID_POLICIES,
    seed: str = "bpmndiff-taxonomy",
) -> dict[str, Any]:
    """Generate a k=1/2/4 suite spanning every operation in the diff taxonomy."""
    dataset = Path(dataset_dir)
    output = Path(out_dir)
    output.mkdir(parents=True, exist_ok=True)
    selected_bases = list(bases)
    selected_k = tuple(k_values)
    selected_policies = tuple(policies)
    if not set(selected_k) <= set(K_VALUES):
        raise ValueError(f"taxonomy dataset supports k values {K_VALUES}")
    if set(selected_policies) - set(ID_POLICIES):
        raise ValueError(f"unknown ID policy: {sorted(set(selected_policies) - set(ID_POLICIES))}")
    unknown_bases = set(selected_bases) - set(_TAXONOMY_MUTATION_PLANS)
    if unknown_bases:
        raise GeneratorError(f"no taxonomy mutation schedule for base(s): {sorted(unknown_bases)}")

    manifest: dict[str, Any] = {
        "schema": "bpmndiff-taxonomy-synthetic-v1",
        "seed": seed,
        "base_dataset": _display_path(dataset),
        "taxonomy_operations": sorted(_ELEMENT_OF),
        "bases": [],
    }

    for base_id in selected_bases:
        source = dataset / f"{base_id}.bpmn"
        if not source.is_file():
            raise GeneratorError(f"base diagram {base_id!r} not found in {dataset}")
        original_model = load_model(str(source))
        base_output = output / base_id
        base_output.mkdir(parents=True, exist_ok=True)
        original_copy = base_output / "reference.bpmn"
        shutil.copyfile(source, original_copy)
        base_entry: dict[str, Any] = {
            "base_id": base_id,
            "source": _display_path(source),
            "reference": _relative(original_copy, output),
            "reference_model": {
                "name": original_model.name,
                "nodes": len(original_model.nodes),
                "edges": len(original_model.edges),
                "lanes": list(original_model.lanes),
            },
            "variants": [],
        }

        for k in selected_k:
            kinds = _TAXONOMY_MUTATION_PLANS[base_id][k]
            fixture_kinds = set(kinds) & {
                "boundary_change",
                "delete_lane",
                "sequentialize",
                "inline_subprocess",
            }
            reference_variant = base_output / f"reference_k{k}.bpmn"
            fixtures = _write_taxonomy_reference(
                source, reference_variant, fixture_kinds
            )
            reference_model = load_model(str(reference_variant))
            specs = _plan_taxonomy_mutations(reference_model, kinds)

            for policy in selected_policies:
                variant_name = f"k{k}_{policy}"
                variant_path = base_output / f"{variant_name}.bpmn"
                mutator = DiagramMutator(reference_variant)
                mutation_records = [mutator.apply(spec) for spec in specs]
                result = mutator.finish(
                    variant_path,
                    rewrite_ids=policy == "newids",
                    salt=f"{seed}:{base_id}:{variant_name}",
                )
                variant_model = result["variant_model"]
                node_map = result["node_map"]
                lane_map = result["lane_map"]
                ground_truth = build_ground_truth(
                    reference_model,
                    variant_model,
                    node_map,
                    lane_map,
                    mutations=mutation_records,
                    id_map=result["id_map"],
                )
                gt_path = base_output / f"{variant_name}.groundtruth.json"
                gt_path.write_text(
                    json.dumps(
                        {
                            "schema_version": "change-v1",
                            "dataset": "bpmndiff-taxonomy-synthetic-v1",
                            "base_id": base_id,
                            "variant": variant_name,
                            "k": k,
                            "id_policy": policy,
                            "fixtures": fixtures,
                            "mutations": mutation_records,
                            "operations": ground_truth,
                        },
                        indent=2,
                        ensure_ascii=False,
                    )
                    + "\n",
                    encoding="utf-8",
                )
                base_entry["variants"].append(
                    {
                        "variant": variant_name,
                        "k": k,
                        "id_policy": policy,
                        "reference": _relative(reference_variant, output),
                        "path": _relative(variant_path, output),
                        "ground_truth": _relative(gt_path, output),
                        "fixtures": fixtures,
                        "mutations": [record["kind"] for record in mutation_records],
                        "node_map": node_map,
                        "lane_map": lane_map,
                        "counts": {
                            "operations": len(ground_truth),
                            "nodes": len(variant_model.nodes),
                            "edges": len(variant_model.edges),
                        },
                    }
                )

        manifest["bases"].append(base_entry)

    manifest_path = output / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return manifest


def generate_default_dataset(
    *,
    dataset_dir: str | Path | None = None,
    out_dir: str | Path | None = None,
    bases: Iterable[str] = DEFAULT_BASES,
    seed: str = "bpmndiff",
) -> dict[str, Any]:
    repo = Path(__file__).resolve().parent.parent
    dataset = Path(dataset_dir) if dataset_dir else (
        repo
        / "dataset"
        / "BPMN Diagrams Dataset of Functional Requirements"
        / "Converted XPDL"
    )
    output = Path(out_dir) if out_dir else repo / "dataset" / "synthetic"
    return generate_dataset(dataset, output, bases=bases, seed=seed)


# ---------------------------------------------------------------------------
# Noise pair generation
# ---------------------------------------------------------------------------
def generate_noise_pairs(
    dataset_dir: str | Path,
    out_dir: str | Path,
    *,
    count: int = 10,
    seed: str = "bpmndiff-noise",
) -> dict[str, Any]:
    """Generate ``count`` noise pairs — unrelated model comparisons with ground truth.

    A noise pair compares two models that have no mutation relationship (e.g.
    different base diagrams or two variants from different bases).  Ground truth
    therefore marks every node as unmatched (DELETE_NODE / INSERT_NODE) and every
    flow as unmatched, giving the evaluator a baseline for false-positive rates.

    Returns a manifest describing every noise pair.
    """
    dataset = Path(dataset_dir)
    output = Path(out_dir)
    output.mkdir(parents=True, exist_ok=True)

    rng = __import__("random").Random(seed)

    # Collect all candidate model files across base diagrams.
    candidates: list[tuple[str, Path]] = []
    for entry in sorted(dataset.iterdir()):
        if entry.is_file() and entry.suffix == ".bpmn":
            candidates.append((entry.stem, entry))
        elif entry.is_dir():
            for bpmn_file in sorted(entry.glob("*.bpmn")):
                name = bpmn_file.name
                if name == "reference.bpmn" or name.endswith(".groundtruth.json"):
                    continue
                candidates.append((entry.name, bpmn_file))

    if len(candidates) < 2:
        raise GeneratorError(
            f"need at least 2 candidate models for noise pairs, found {len(candidates)}"
        )

    manifest: dict[str, Any] = {
        "schema": "bpmndiff-noise-v1",
        "seed": seed,
        "count": count,
        "pairs": [],
    }

    for index in range(count):
        left, right = rng.sample(candidates, 2)
        left_id, left_path = left
        right_id, right_path = right

        pair_name = f"noise_{index:02d}"
        pair_dir = output / pair_name
        pair_dir.mkdir(parents=True, exist_ok=True)

        reference = load_model(str(left_path))
        variant = load_model(str(right_path))

        # Copy both models into the pair directory for self-containment.
        ref_copy = pair_dir / "reference.bpmn"
        var_copy = pair_dir / "variant.bpmn"
        shutil.copyfile(left_path, ref_copy)
        shutil.copyfile(right_path, var_copy)

        # Build ground truth: every node in reference is deleted, every node in
        # variant is inserted, every flow is deleted/inserted.  No alignment.
        ground_truth: list[dict[str, Any]] = []

        for node_id in sorted(reference.nodes):
            node = reference.nodes[node_id]
            ground_truth.append(
                _envelope(
                    "DELETE_NODE",
                    _node_payload(reference, node_id),
                    None,
                    f"removed {node.kind}: {node.display_name}",
                    label="unmatched",
                )
            )

        for node_id in sorted(variant.nodes):
            node = variant.nodes[node_id]
            ground_truth.append(
                _envelope(
                    "INSERT_NODE",
                    None,
                    _node_payload(variant, node_id),
                    f"added {node.kind}: {node.display_name}",
                    label="unmatched",
                )
            )

        # Flows: all deleted from reference, all inserted in variant.
        for edge in sorted(reference.edges, key=lambda e: e.id):
            ground_truth.append(
                _envelope(
                    "DELETE_FLOW",
                    _flow_payload(reference, edge),
                    None,
                    f'flow removed from "{reference.nodes[edge.source].display_name}" to '
                    f'"{reference.nodes[edge.target].display_name}"',
                    label="unmatched",
                )
            )

        for edge in sorted(variant.edges, key=lambda e: e.id):
            ground_truth.append(
                _envelope(
                    "INSERT_FLOW",
                    None,
                    _flow_payload(variant, edge),
                    f'flow added from "{variant.nodes[edge.source].display_name}" to '
                    f'"{variant.nodes[edge.target].display_name}"',
                    label="unmatched",
                )
            )

        ground_truth.sort(
            key=lambda record: (
                record["change"]["category"],
                record["change"]["type"],
                str(record["change"].get("before") or record["change"].get("after")),
            )
        )

        gt_path = pair_dir / "groundtruth.json"
        gt_path.write_text(
            json.dumps(
                {
                    "schema_version": "change-v1",
                    "dataset": "bpmndiff-noise-v1",
                    "pair": pair_name,
                    "reference": str(ref_copy),
                    "variant": str(var_copy),
                    "reference_base": left_id,
                    "variant_base": right_id,
                    "operations": ground_truth,
                },
                indent=2,
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )

        manifest["pairs"].append(
            {
                "pair": pair_name,
                "reference": str(ref_copy),
                "variant": str(var_copy),
                "ground_truth": str(gt_path),
                "reference_base": left_id,
                "variant_base": right_id,
                "reference_nodes": len(reference.nodes),
                "variant_nodes": len(variant.nodes),
                "reference_edges": len(reference.edges),
                "variant_edges": len(variant.edges),
                "expected_operations": len(ground_truth),
            }
        )

    manifest_path = output / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return manifest
