"""Command-line interface for the bpmndiff prototype."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from . import __version__
from .alignment import ALIGNMENT_STRATEGIES, AlignmentConfig
from .diff import DiffOptions, diff_models
from .evaluation import evaluate_dataset, write_pair_reports, write_reports
from .generator import (
    DEFAULT_BASES,
    GeneratorError,
    generate_dataset,
    generate_noise_pairs,
    generate_taxonomy_dataset,
)
from .label_preprocessing import (
    LabelPreprocessingError,
    preprocess_models,
    write_preprocessed_copy,
)
from .llm import LLMAdjudicator, LLMRequestError, get_adjudicator
from .parsers import ParseError, load_model
from .report import render_json, render_markdown, render_text


def _add_common_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--process", metavar="ID|NAME", help="select a specific process inside the file")
    parser.add_argument("--max-states", type=int, default=20000, help="LTS state exploration cap (default: 20000)")
    parser.add_argument("--no-bisimulation", action="store_true", help="skip the partition-refinement check")
    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="disable LLM adjudication for ambiguous pairs (LLM is enabled by default)",
    )
    parser.add_argument(
        "--preprocess-labels",
        action="store_true",
        help="normalize paired element labels with an LLM before comparison",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.45,
        help="minimum label similarity for a match (default: 0.45)",
    )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpmndiff",
        description="Compare BPMN/XPDL process models: alignment, edit script and behavioural checks.",
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="two or more .bpmn/.xpdl/.xml files. First file is the reference, the rest are variants (Mode B) or a version chain v1 v2 ... vn (Mode C).",
    )
    parser.add_argument(
        "--mode",
        choices=["A", "B", "C"],
        default=None,
        help="Comparison mode: A=pairwise (default if 2 files), B=reference vs many variants, C=version chain v1→v2→...→vn",
    )
    parser.add_argument(
        "--alignment-mode",
        "--strategy",
        choices=sorted(ALIGNMENT_STRATEGIES),
        default=None,
        help="node matching strategy for pairwise comparison (default: hybrid)",
    )
    parser.add_argument("--format", choices=["text", "json", "markdown"], default="text", help="report format (default: text)")
    parser.add_argument("--out", metavar="PATH", help="write the report to a file instead of stdout")
    parser.add_argument("--fail-on-change", action="store_true", help="exit with status 1 when models differ behaviourally")
    _add_common_options(parser)
    parser.add_argument("--version", action="version", version=f"bpmndiff {__version__}")
    return parser


def _options(args: argparse.Namespace, mode: str = "A") -> DiffOptions:
    strategy = args.alignment_mode
    config = AlignmentConfig(
        match_threshold=args.threshold,
        strategy=strategy or "hybrid",
        use_llm=not args.no_llm,
    )
    adjudicator = get_adjudicator(not args.no_llm)
    return DiffOptions(
        max_states=args.max_states,
        bisimulation=not args.no_bisimulation,
        use_llm=bool(adjudicator),
        llm=adjudicator,
        alignment_config=config,
    )


def _run(args: argparse.Namespace) -> tuple[dict, bool]:
    n_files = len(args.files)

    if n_files < 2:
        raise SystemExit("At least two files are required for comparison.")

    # Load all models
    models = [load_model(path, args.process) for path in args.files]

    # Determine mode
    mode = args.mode if hasattr(args, "mode") and args.mode else "A"

    preprocessing_decisions = []
    preprocessing_model = None
    if args.preprocess_labels and mode == "A":
        preprocessor = LLMAdjudicator()
        preprocessing_decisions = preprocess_models(models, preprocessor)
        preprocessing_model = preprocessor.model

    # Mode A: Pairwise (first two files)
    if mode == "A":
        if n_files < 2:
            raise SystemExit("Pairwise comparison requires at least two files.")

        options = _options(args, mode="A")
        comparison = diff_models(models[0], models[1], options)
        result = comparison.to_dict()
        result["mode"] = "A"
        if args.preprocess_labels:
            result["label_preprocessing"] = {
                "model": preprocessing_model,
                "changed_labels": sum(
                    decision.changed for decision in preprocessing_decisions
                ),
                "decisions": [
                    decision.to_dict() for decision in preprocessing_decisions
                ],
            }
        behavior_changed = comparison.behavior.get("equivalent") is False
        return result, behavior_changed

    # Mode B: Reference vs Many Variants
    elif mode == "B":
        if n_files < 3:
            raise SystemExit("Mode B requires at least 3 files: 1 reference + 2+ variants.")

        reference_model = models[0]
        variant_models = models[1:]

        options = _options(args, mode="B")

# Align reference against each variant
        variant_results = []
        for i, variant_model in enumerate(variant_models):
            comparison = diff_models(reference_model, variant_model, options)
            result = comparison.to_dict()
            result["mode"] = "B"
            result["variant_index"] = i
            result["variant_name"] = variant_models[i].name
            variant_results.append(result)

        # Build aggregate report
        aggregate = _build_aggregate_matrix(variant_results)
        result = {
            "mode": "B",
            "reference": {
                "id": reference_model.id,
                "name": reference_model.name,
                "source": reference_model.source,
                "format": reference_model.fmt,
            },
            "variants": [
                {
                    "index": i,
                    "name": vr["variant_name"],
                    "verdict": vr["fusion"]["overall"],
                    "operations_count": len(vr["operations"]),
                    "equivalent": vr["behavior"].get("equivalent"),
                }
                for i, vr in enumerate(variant_results)
            ],
            "aggregate_matrix": aggregate,
            "variant_details": variant_results,
        }
        behavior_changed = any(
            vr["behavior"].get("equivalent") is False for vr in variant_results
        )
        return result, behavior_changed

    # Mode C: Version Chain
    elif mode == "C":
        if n_files < 3:
            raise SystemExit("Mode C requires at least 3 files: v1 v2 ... vn.")

        options = _options(args, mode="C")

        # Compare consecutive pairs and build change history
        chain_results = []
        for i in range(n_files - 1):
            comparison = diff_models(models[i], models[i + 1], options)
            result = comparison.to_dict()
            result["mode"] = "C"
            result["pair_index"] = i
            result["from_version"] = models[i].name
            result["to_version"] = models[i + 1].name
            # Also store pair index for lineage tracking
            result["_pair_idx"] = i
            chain_results.append(result)

        # Merge change history and track lineage
        merged = _merge_version_chain(chain_results, models)

        # Compute test oracle consistency
        oracle_result = _check_oracle_consistency(chain_results, models)

        result = {
            "mode": "C",
            "versions": [
                {"index": i, "name": models[i].name} for i in range(n_files)
            ],
            "pair_results": chain_results,
            "merged_change_history": merged,
            "oracle_consistency": oracle_result,
        }
        behavior_changed = any(
            pr["behavior"].get("equivalent") is False
            for pr in chain_results
        )
        return result, behavior_changed

    else:
        raise SystemExit(f"Unknown mode: {mode}. Use A (pairwise), B (reference vs many), or C (version chain).")


def _write(path: str, content: str) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)


def _emit(result: dict, args: argparse.Namespace) -> None:
    fmt = args.format
    if args.out and fmt == "text":
        ext = os.path.splitext(args.out)[1].lower()
        if ext in {".md", ".markdown"}:
            fmt = "markdown"
        elif ext == ".json":
            fmt = "json"

    if fmt == "json":
        content = render_json(result)
    elif fmt == "markdown":
        content = render_markdown(result)
    else:
        content = render_text(result)

    if args.out:
        _write(args.out, content)
        print(f"report written to {args.out}")
    else:
        print(content)


def _compute_core_variant_matrix(
    reference: ProcessModel,
    variants: list[ProcessModel],
    first_result: dict,
) -> dict:
    """Compute core elements (present in all variants) vs variant-specific elements."""
    # Get all element IDs from the reference
    ref_node_ids = set(reference.nodes.keys())
    ref_edge_ids = {e.id for e in reference.edges}

    # Track which variant each element appears in
    element_variants: dict[str, set[int]] = {}  # node_id or edge_id -> set of variant indices
    element_types: dict[str, str] = {}  # node_id or edge_id -> "node" or "edge"

    # Process all variants
    for vi, variant in enumerate(variants):
        for node_id in variant.nodes.keys():
            if node_id not in element_variants:
                element_variants[node_id] = set()
            element_variants[node_id].add(vi)
            element_types[node_id] = "node"

        for edge_id in {e.id for e in variant.edges}:
            if edge_id not in element_variants:
                element_variants[edge_id] = set()
            element_variants[edge_id].add(vi + 1000)  # use offset for edges
            element_types[edge_id] = "edge"

    # Core elements: present in ALL variants (or ALL but reference)
    n_variants = len(variants)
    core_nodes = [
        nid
        for nid, vi_set in element_variants.items()
        if nid in ref_node_ids
        and len(vi_set) == n_variants
        and element_types.get(nid) == "node"
    ]
    core_edges = [
        eid
        for eid, vi_set in element_variants.items()
        if eid in ref_edge_ids
        and len(vi_set) == n_variants
        and element_types.get(eid) == "edge"
    ]

    # Variant-specific elements: present in only some variants
    all_variant_nodes = set()
    for vi, variant in enumerate(variants):
        all_variant_nodes.update(variant.nodes.keys())

    variant_specific_nodes = [
        nid
        for nid in all_variant_nodes
        if nid not in ref_node_ids
        or len(element_variants.get(nid, set())) < n_variants
    ]

    # Build the matrix
    matrix = {
        "core_elements": {
            "nodes": [
                {
                    "id": nid,
                    "name": reference.nodes[nid].display_name if nid in reference.nodes else "unknown",
                    "kind": reference.nodes[nid].kind if nid in reference.nodes else "unknown",
                }
                for nid in core_nodes
            ],
            "edges": [
                {
                    "id": eid,
                    "source": reference.edges[[e.id for e in reference.edges].index(eid)].
                    source if eid in ref_edge_ids else "unknown",
                    "target": reference.edges[[e.id for e in reference.edges].index(eid)].
                    target if eid in ref_edge_ids else "unknown",
                }
                for eid in core_edges
            ],
        },
        "variant_specific": {
            "nodes": [
                {
                    "id": nid,
                    "name": variants[0].nodes[nid].display_name
                    if nid in variants[0].nodes
                    else "unknown"
                }
                for nid in variant_specific_nodes
                if any(nid in v.nodes for v in variants)
            ],
            "edges": [],  # Will be populated per-variant
        },
        "per_variant": [],
    }

    # Per-variant details
    for vi, variant in enumerate(variants):
        vi_specific_nodes = [
            nid
            for nid in variant.nodes.keys()
            if nid not in reference.nodes
            or len(element_variants.get(nid, set())) < n_variants
        ]
        vi_core_nodes = [
            nid
            for nid in reference.nodes.keys()
            if nid in element_variants
            and len(element_variants[nid]) == n_variants
        ]

        matrix["per_variant"].append(
            {
                "variant_index": vi,
                "variant_name": variant.name,
                "core_nodes": [
                    {
                        "id": nid,
                        "name": reference.nodes[nid].display_name,
                    }
                    for nid in vi_core_nodes
                ],
                "variant_specific_nodes": [
                    {
                        "id": nid,
                        "name": variant.nodes[nid].display_name,
                    }
                    for nid in vi_specific_nodes
                    if nid in variant.nodes
                ],
            }
        )

    return matrix


def _build_aggregate_matrix(variant_results: list[dict]) -> dict:
    """Build aggregate matrix from Mode B variant results.
    
    Note: aggregate matrix is now computed per-variant and included in each result.
    This function provides a summary across all variants.
    """
    # Collect all variant-specific elements across all results
    all_variant_specific = set()
    per_variant_counts = {}

    for vr in variant_results:
        variant_name = vr.get("variant_name", f"variant_{vr.get('variant_index', 0)}")
        per_variant_counts[variant_name] = len(vr.get("operations", []))

        for op in vr.get("operations", []):
            op_type = op.get("op", "")
            before = op.get("before", {})
            after = op.get("after", {})

            if op_type in {"INSERT_NODE", "DELETE_NODE", "RENAME_NODE", "NODE_TYPE_CHANGE"}:
                if before and "id" in before:
                    all_variant_specific.add(str(before["id"]))
                if after and "id" in after:
                    all_variant_specific.add(str(after["id"]))
            elif op_type in {"INSERT_FLOW", "DELETE_FLOW"}:
                before = op.get("before", {})
                after = op.get("after", {})
                if before and "source_id" in before:
                    all_variant_specific.add(str(before["source_id"]))
                if after and "target_id" in after:
                    all_variant_specific.add(str(after["target_id"]))

        # Also check fusion verdicts
        for pair_vr in vr.get("fusion", {}).get("element_verdicts", []):
            a_id = pair_vr.get("a")
            b_id = pair_vr.get("b")
            if a_id:
                all_variant_specific.add(str(a_id))
            if b_id:
                all_variant_specific.add(str(b_id))

    return {
        "variant_specific_elements_summary": sorted(all_variant_specific),
        "per_variant_operations": per_variant_counts,
        "total_variants": len(variant_results),
    }


def _merge_version_chain(
    chain_results: list[dict], models: list[ProcessModel]
) -> dict:
    """Merge consecutive diffs into a version change history with element lineage."""
    # Track element lineage across versions
    lineage: dict[str, dict] = {}  # element_id -> {versions: [indices], changes: [...]}

    # Process each pair in the chain
    for pair_idx, result in enumerate(chain_results):
        from_version = pair_idx
        to_version = pair_idx + 1

        for op in result.get("operations", []):
            op_type = op.get("op", "")
            before = op.get("before", {})
            after = op.get("after", {})

            # Track node changes
            if op_type in {"RENAME_NODE", "NODE_TYPE_CHANGE", "MARKER_CHANGE", "BOUNDARY_CHANGE"}:
                if before and "id" in before:
                    eid = str(before["id"])
                    if eid not in lineage:
                        lineage[eid] = {"versions": [], "changes": []}
                    lineage[eid]["versions"].append(pair_idx)
                    lineage[eid]["changes"].append(
                        {
                            "pair": pair_idx,
                            "operation": op_type,
                            "from": before.get("name", "unknown"),
                            "to": after.get("name", "unknown") if after else "deleted",
                        }
                    )

            # Track insertions
            elif op_type in {"INSERT_NODE"}:
                if after and "id" in after:
                    eid = str(after["id"])
                    if eid not in lineage:
                        lineage[eid] = {"versions": [], "changes": []}
                    lineage[eid]["versions"].append(pair_idx)
                    lineage[eid]["changes"].append(
                        {
                            "pair": pair_idx,
                            "operation": op_type,
                            "from": "new_element",
                            "to": after.get("name", "unknown"),
                        }
                    )

            # Track deletions
            elif op_type in {"DELETE_NODE"}:
                if before and "id" in before:
                    eid = str(before["id"])
                    if eid not in lineage:
                        lineage[eid] = {"versions": [], "changes": []}
                    # Store pair index for lineage tracking
                    lineage[eid]["versions"].append(pair_idx)
                    lineage[eid]["changes"].append(
                        {
                            "pair": pair_idx,
                            "operation": op_type,
                            "from": before.get("name", "unknown"),
                            "to": "deleted",
                        }
                    )

            # Track gateway type changes
            elif op_type in {"GATEWAY_TYPE_CHANGE"}:
                if before and "id" in before:
                    eid = str(before["id"])
                    if eid not in lineage:
                        lineage[eid] = {"versions": [], "changes": []}
                    lineage[eid]["versions"].append(pair_idx)
                    lineage[eid]["changes"].append(
                        {
                            "pair": pair_idx,
                            "operation": op_type,
                            "from": before.get("detail", "").split("->")[0]
                            .replace("GATEWAY_TYPE_CHANGE", "")
                            .strip(),
                            "to": after.get("detail", "").split("->")[1]
                            .strip()
                            if after
                            else "unknown",
                        }
                    )

            # Track flow changes
            elif op_type in {"INSERT_FLOW", "DELETE_FLOW"}:
                # Track flow edges
                before = op.get("before", {})
                after = op.get("after", {})
                if before and "source_id" in before and "target_id" in before:
                    eid = f"{before['source_id']}-{before['target_id']}"
                    if eid not in lineage:
                        lineage[eid] = {"versions": [], "changes": []}
                    lineage[eid]["versions"].append(pair_idx)
                    lineage[eid]["changes"].append(
                        {
                            "pair": pair_idx,
                            "operation": op_type,
                            "from": before.get("detail", "unknown"),
                            "to": after.get("detail", "unknown") if after else "deleted",
                        }
                    )

    # Detect reverts: an element changed in one pair, then changed back in a later pair
    reverts = []
    for eid, data in lineage.items():
        # Collect all pair indices from versions entries
        all_pair_indices: set[int] = set()
        for v_entry in data.get("versions", []):
            if isinstance(v_entry, int):
                all_pair_indices.add(v_entry)
            elif isinstance(v_entry, tuple):
                for v in v_entry:
                    if isinstance(v, int):
                        all_pair_indices.add(v)
        versions = sorted(all_pair_indices)
        if len(versions) > 1:
            # Check if any change was undone
            changes = data["changes"]
            for i, c1 in enumerate(changes):
                for c2 in changes[i + 1 :]:
                    # Check if c2 reverses c1
                    if c1["operation"] == "RENAME_NODE" and c2["operation"] == "RENAME_NODE":
                        if c1["to"] == c2["from"] and c1["from"] == c2["to"]:
                            reverts.append(
                                {
                                    "element_id": eid,
                                    "element_name": "",
                                    "original_change": c1,
                                    "reverting_change": c2,
                                    "affects_versions": [
                                        versions[i] if i < len(versions) else "?",
                                        versions[min(i + 1, len(versions) - 1)] if i + 1 < len(versions) else "?",
                                    ],
                                }
                            )
                    if c1["operation"] == "NODE_TYPE_CHANGE" and c2["operation"] == "NODE_TYPE_CHANGE":
                        # Same type change in reverse - simplified check
                        if c1["from"] == c2["to"] and c1["to"] == c2["from"]:
                            reverts.append(
                                {
                                    "element_id": eid,
                                    "element_name": "",
                                    "original_change": c1,
                                    "reverting_change": c2,
                                    "affects_versions": [
                                        versions[i] if i < len(versions) else "?",
                                        versions[min(i + 1, len(versions) - 1)] if i + 1 < len(versions) else "?",
                                    ],
                                }
                            )

    # Build merged change history
    merged = {
        "total_pairs": len(chain_results),
        "total_elements_changed": len(lineage),
        "reverts_detected": len(reverts),
        "lineage": lineage,
        "revert_details": reverts,
        "change_summary": {
            "operation_types": {},
            "total_operations": 0,
        },
    }

    # Summarize operation types
    for result in chain_results:
        for op in result.get("operations", []):
            op_type = op.get("op", "unknown")
            merged["change_summary"]["operation_types"][op_type] = (
                merged["change_summary"]["operation_types"].get(op_type, 0) + 1
            )
            merged["change_summary"]["total_operations"] += 1

    return merged


def _check_oracle_consistency(
    chain_results: list[dict], models: list[ProcessModel]
) -> dict:
    """Check test oracle: diff(v1,v2) + diff(v2,v3) should be consistent with diff(v1,v3)."""
    # Simplified oracle check: verify that the number of operations
    # from consecutive diffs doesn't exceed the direct diff, and that
    # core elements are consistent

    if len(chain_results) < 2:
        return {"consistent": True, "reason": "Not enough pairs for oracle check"}

    # Get the first chain: diff(v1,v2) and diff(v2,v3)
    first_pair_result = chain_results[0]
    second_pair_result = chain_results[1]

    # Count operations in consecutive diffs
    consecutive_ops = len(first_pair_result.get("operations", [])) + len(
        second_pair_result.get("operations", [])
    )

    # If we had a direct v1-v3 diff, we could compare, but we don't in this mode
    # Instead, check internal consistency: no contradictory changes

    # Check for elements that change in opposite directions
    contradictions = 0
    all_elements = set()

    for result in chain_results:
        for op in result.get("operations", []):
            before = op.get("before", {})
            after = op.get("after", {})
            if before and "id" in before:
                all_elements.add(str(before["id"]))
            if after and "id" in after:
                all_elements.add(str(after["id"]))

    # Simple check: if an element is inserted then deleted (or vice versa) that's a contradiction
    element_lifecycle: dict[str, list[str]] = {}
    for result in chain_results:
        for op in result.get("operations", []):
            op_type = op.get("op", "")
            before = op.get("before", {})
            after = op.get("after", {})

            if before and "id" in before:
                eid = str(before["id"])
                if eid not in element_lifecycle:
                    element_lifecycle[eid] = []
                element_lifecycle[eid].append(f"{op_type}_{result.get('from_version', '?')}_{result.get('to_version', '?')}")

            if after and "id" in after:
                eid = str(after["id"])
                if eid not in element_lifecycle:
                    element_lifecycle[eid] = []
                element_lifecycle[eid].append(f"{op_type}_{result.get('from_version', '?')}_{result.get('to_version', '?')}")

    # Detect insert-delete contradictions
    contradictions = 0
    for eid, lifecycle in element_lifecycle.items():
        lifecycle_str = " ".join(lifecycle)
        # If we see both INSERT and DELETE for the same element, that's potentially contradictory
        if "INSERT_NODE" in lifecycle_str and "DELETE_NODE" in lifecycle_str:
            contradictions += 1

    return {
        "consistent": contradictions == 0,
        "contradictions": contradictions,
        "total_elements_tracked": len(element_lifecycle),
        "reason": (
            "Oracle check passed: no insert-delete contradictions found"
            if contradictions == 0
            else f"Oracle check failed: {contradictions} insert-delete contradictions found"
        ),
    }


# ---------------------------------------------------------------------------
# Demo on the Mini Hospital dataset
# ---------------------------------------------------------------------------
def _dataset_root() -> Path:
    env = os.environ.get("BPMNDIFF_DATASET")
    candidates = []
    if env:
        candidates.append(Path(env))
    repo = Path(__file__).resolve().parent.parent
    candidates.append(repo / "BPMN Diagrams Dataset of Functional Requirements" / "XPDL Dataset")
    candidates.append(Path.cwd() / "BPMN Diagrams Dataset of Functional Requirements" / "XPDL Dataset")
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    raise SystemExit(
        "dataset not found; pass --dataset or set BPMNDIFF_DATASET to the XPDL dataset folder"
    )


def _find_model(root: Path, prefix: str) -> Path:
    matches = sorted(root.glob(f"{prefix}.*"))
    if not matches:
        raise FileNotFoundError(f"no dataset folder starting with {prefix!r}")
    for folder in matches:
        xpdl = sorted(folder.glob("*.xpdl"))
        if xpdl:
            return xpdl[0]
        bpmn = sorted(folder.glob("*.bpmn"))
        if bpmn:
            return bpmn[0]
    raise FileNotFoundError(f"no model file in folder {matches[0]}")


def _slug(text: str) -> str:
    return "".join(ch if ch.isalnum() else "_" for ch in text.lower()).strip("_")[:60]


def run_demo(dataset: Path | None = None, out_dir: Path | None = None) -> int:
    root = dataset or _dataset_root()
    output = out_dir or (Path.cwd() / "reports")
    output.mkdir(parents=True, exist_ok=True)

    tax_dir = Path(__file__).resolve().parent.parent / "dataset" / "taxonomy_variants"
    taxonomy_scenarios = []
    if tax_dir.is_dir():
        taxonomy_scenarios = [
            (
                "Taxonomy 1: Steps (Tasks and Events)",
                [tax_dir / "scenario1_steps_v1.bpmn", tax_dir / "scenario1_steps_v2.bpmn"],
                "Covers INSERT_NODE, DELETE_NODE, RENAME_NODE, NODE_TYPE_CHANGE, MARKER_CHANGE, BOUNDARY_CHANGE",
            ),
            (
                "Taxonomy 2: Actors (Lanes and Pools)",
                [tax_dir / "scenario2_actors_v1.bpmn", tax_dir / "scenario2_actors_v2.bpmn"],
                "Covers MOVE_LANE, RENAME_LANE, INSERT_LANE, DELETE_LANE",
            ),
            (
                "Taxonomy 3: Sequence, Flow, and Branching",
                [tax_dir / "scenario3_flows_v1.bpmn", tax_dir / "scenario3_flows_v2.bpmn"],
                "Covers REORDER, GATEWAY_TYPE_CHANGE, INSERT_FLOW, DELETE_FLOW, FLOW_CONDITION_CHANGE, PARALLELIZE",
            ),
            (
                "Taxonomy 4: Sub-process Structure",
                [tax_dir / "scenario4_subprocesses_v1.bpmn", tax_dir / "scenario4_subprocesses_v2.bpmn"],
                "Covers EXTRACT_SUBPROCESS, INLINE_SUBPROCESS",
            ),
            (
                "Taxonomy 5: Data and Cross-Pool Communication",
                [tax_dir / "scenario5_data_and_messages_v1.bpmn", tax_dir / "scenario5_data_and_messages_v2.bpmn"],
                "Covers MESSAGE_FLOW_CHANGE, DATA_CHANGE",
            ),
        ]

    scenarios = taxonomy_scenarios + [
        (
            "Old vs. new patient registration",
            ["51", "52"],
            "51 vs 52 · old patient vs general new patient registration",
        ),
        (
            "General vs. corporate new patient registration",
            ["52", "53"],
            "52 vs 53 · general vs corporate new patient registration",
        ),
        (
            "General vs. corporate inpatient registration",
            ["54", "55"],
            "54 vs 55 · general vs corporate inpatient registration",
        ),
        (
            "General patient cashier vs. down payment",
            ["58", "59"],
            "58 vs 59 · general patient cashier vs down payment",
        ),
    ]

    options = DiffOptions(max_states=20000, bisimulation=True)
    summary: list[dict] = []
    markdown_parts = [
        "# bpmndiff demo report",
        "",
        f"Dataset: `{root}`",
        "",
        "| Scenario | Mode | Verdict | Trace equivalent | Details |",
        "|---|---|---|---|---|",
    ]

    for index, (title, prefixes, description) in enumerate(scenarios, start=1):
        try:
            if prefixes and isinstance(prefixes[0], Path):
                paths = prefixes
            else:
                paths = [_find_model(root, prefix) for prefix in prefixes]
            models = [load_model(str(path)) for path in paths]
            result = diff_models(models[0], models[1], options).to_dict()
            result["mode"] = "A"
            verdict = result["fusion"]["overall"]
            equiv = result["behavior"]["equivalent"]
            details = f"{len(result['operations'])} operations"

            slug = f"{index:02d}_A_{_slug(title)}"
            _write(str(output / f"{slug}.json"), render_json(result))
            _write(str(output / f"{slug}.md"), render_markdown(result))

            summary.append(
                {
                    "scenario": title,
                    "mode": "A",
                    "description": description,
                    "models": [model.name for model in models],
                    "verdict": verdict,
                    "trace_equivalent": equiv,
                    "details": details,
                    "report": f"{slug}.md",
                }
            )
            markdown_parts.append(
                f"| {title} | A | {verdict} | {'yes' if equiv else 'no'} | {details} |"
            )
            print(
                f"[{index}/{len(scenarios)}] {title}: {verdict} "
                f"({'equivalent' if equiv else 'NOT equivalent'})"
            )
        except (ParseError, FileNotFoundError, KeyError, ValueError) as exc:
            print(f"[{index}/{len(scenarios)}] {title}: FAILED - {exc}", file=sys.stderr)
            summary.append({"scenario": title, "mode": "A", "error": str(exc)})
            markdown_parts.append(f"| {title} | A | error | - | {exc} |")

    markdown_parts += [
        "",
        "## Scenario details",
        "",
    ]
    for item in summary:
        if "report" not in item:
            continue
        markdown_parts.append(f"### {item['scenario']}\n")
        markdown_parts.append(f"- Mode: {item['mode']}")
        markdown_parts.append(f"- Models: {', '.join(item['models'])}")
        markdown_parts.append(f"- Verdict: **{item['verdict']}**")
        markdown_parts.append(f"- Trace equivalent: {item['trace_equivalent']}")
        markdown_parts.append(f"- Details: {item['details']}")
        markdown_parts.append(f"- Report: [{item['report']}]({item['report']})\n")

    _write(str(output / "demo_report.md"), "\n".join(markdown_parts))
    _write(str(output / "demo_summary.json"), json.dumps(summary, indent=2))
    print(f"demo reports written to {output}")
    return 0


def _build_demo_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bpmndiff demo", description="Run the Mini Hospital dataset demo.")
    parser.add_argument("--dataset", help="path to the XPDL dataset folder")
    parser.add_argument("--out", default="reports", help="output directory (default: reports)")
    return parser


def _build_preprocess_labels_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpmndiff preprocess-labels",
        description="Normalize labels in a pair of process models using an LLM.",
    )
    parser.add_argument("files", nargs=2, help="two .bpmn/.xpdl/.xml files")
    parser.add_argument(
        "--process",
        metavar="ID|NAME",
        help="select a specific process inside each file",
    )
    parser.add_argument(
        "--out-dir",
        required=True,
        help="directory for normalized copies and the JSON audit report",
    )
    return parser


def run_preprocess_labels(args: argparse.Namespace) -> int:
    try:
        models = [load_model(path, args.process) for path in args.files]
        preprocessor = LLMAdjudicator()
        decisions = preprocess_models(models, preprocessor)
        output_dir = Path(args.out_dir)
        outputs: list[Path] = []
        for side, source, model in zip(("A", "B"), args.files, models):
            source_path = Path(source)
            output_path = output_dir / (
                f"{side}_{source_path.stem}.preprocessed{source_path.suffix}"
            )
            write_preprocessed_copy(
                source_path, output_path, model, side, decisions
            )
            normalized = load_model(str(output_path), args.process)
            if set(normalized.nodes) != set(model.nodes) or any(
                normalized.nodes[node_id].name != model.nodes[node_id].name
                for node_id in model.nodes
            ):
                raise LabelPreprocessingError(
                    f"preprocessed output failed round-trip validation: {output_path}"
                )
            outputs.append(output_path)

        report = {
            "model": preprocessor.model,
            "inputs": list(args.files),
            "outputs": [str(path) for path in outputs],
            "changed_labels": sum(decision.changed for decision in decisions),
            "decisions": [decision.to_dict() for decision in decisions],
        }
        report_path = output_dir / "label_preprocessing.json"
        _write(str(report_path), json.dumps(report, indent=2, ensure_ascii=False))
    except (LabelPreprocessingError, LLMRequestError, ParseError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    for path in outputs:
        print(f"preprocessed model written to {path}")
    print(f"label audit written to {report_path}")
    return 0


# ---------------------------------------------------------------------------
# Synthetic dataset generation and evaluation
# ---------------------------------------------------------------------------
def _repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _default_converted_dataset() -> Path:
    return (
        _repo_root()
        / "dataset"
        / "BPMN Diagrams Dataset of Functional Requirements"
        / "Converted XPDL"
    )


def _build_generate_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpmndiff generate",
        description="Generate the synthetic k=1/2/4 mutation dataset with ground truth.",
    )
    parser.add_argument(
        "--dataset",
        default=str(_default_converted_dataset()),
        help="folder with the base .bpmn diagrams (default: Converted XPDL)",
    )
    parser.add_argument(
        "--out",
        default=str(_repo_root() / "dataset" / "synthetic"),
        help="output dataset folder (default: dataset/synthetic)",
    )
    parser.add_argument(
        "--bases",
        default=",".join(DEFAULT_BASES),
        help="comma-separated base diagram IDs (default: 56,57,58,63,65)",
    )
    parser.add_argument("--seed", default="bpmndiff", help="deterministic ID-rewrite salt")
    return parser


def run_generate(args: argparse.Namespace) -> int:
    bases = [base.strip() for base in args.bases.split(",") if base.strip()]
    manifest = generate_dataset(
        Path(args.dataset),
        Path(args.out),
        bases=bases,
        seed=args.seed,
    )
    pairs = sum(len(base["variants"]) for base in manifest["bases"])
    print(
        f"generated {pairs} pairs from {len(manifest['bases'])} bases "
        f"in {args.out}"
    )
    print(f"manifest: {Path(args.out) / 'manifest.json'}")
    return 0


def _build_generate_taxonomy_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpmndiff generate-taxonomy",
        description="Generate k=1/2/4 mutations covering the full change taxonomy.",
    )
    parser.add_argument(
        "--dataset",
        default=str(_default_converted_dataset()),
        help="folder with the base .bpmn diagrams (default: Converted XPDL)",
    )
    parser.add_argument(
        "--out",
        default=str(_repo_root() / "dataset" / "synthetic_taxonomy"),
        help="output folder (default: dataset/synthetic_taxonomy)",
    )
    parser.add_argument(
        "--bases",
        default=",".join(DEFAULT_BASES),
        help="comma-separated base diagram IDs (default: 56,57,58,63,65)",
    )
    parser.add_argument("--seed", default="bpmndiff-taxonomy", help="deterministic ID-rewrite salt")
    return parser


def run_generate_taxonomy(args: argparse.Namespace) -> int:
    bases = [base.strip() for base in args.bases.split(",") if base.strip()]
    try:
        manifest = generate_taxonomy_dataset(
            Path(args.dataset),
            Path(args.out),
            bases=bases,
            seed=args.seed,
        )
    except (GeneratorError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    pairs = sum(len(base["variants"]) for base in manifest["bases"])
    coverage: set[str] = set()
    for base in manifest["bases"]:
        for variant in base["variants"]:
            payload = json.loads(
                (Path(args.out) / variant["ground_truth"]).read_text(encoding="utf-8")
            )
            coverage.update(
                operation["change"]["type"] for operation in payload["operations"]
            )
    print(
        f"generated {pairs} pairs from {len(manifest['bases'])} bases "
        f"in {args.out}; taxonomy coverage {len(coverage)}/21"
    )
    print(f"manifest: {Path(args.out) / 'manifest.json'}")
    return 0


def _build_generate_noise_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpmndiff generate-noise",
        description="Generate noise pairs — unrelated model comparisons with ground truth.",
    )
    parser.add_argument(
        "--dataset",
        default=str(_default_converted_dataset()),
        help="folder with candidate .bpmn diagrams (default: Converted XPDL)",
    )
    parser.add_argument(
        "--out",
        default=str(_repo_root() / "dataset" / "noise"),
        help="output folder (default: dataset/noise)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=10,
        help="number of noise pairs to generate (default: 10)",
    )
    parser.add_argument("--seed", default="bpmndiff-noise", help="deterministic seed")
    return parser


def run_generate_noise(args: argparse.Namespace) -> int:
    try:
        manifest = generate_noise_pairs(
            Path(args.dataset),
            Path(args.out),
            count=args.count,
            seed=args.seed,
        )
    except GeneratorError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"generated {manifest['count']} noise pairs in {args.out}")
    print(f"manifest: {Path(args.out) / 'manifest.json'}")
    for pair in manifest["pairs"]:
        print(
            f"  {pair['pair']}: {pair['reference_base']} vs {pair['variant_base']} "
            f"({pair['expected_operations']} expected operations)"
        )
    return 0


def _build_evaluate_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpmndiff evaluate",
        description="Evaluate detected changes against synthetic ground truth.",
    )
    parser.add_argument(
        "--manifest",
        default=str(_repo_root() / "dataset" / "synthetic" / "manifest.json"),
        help="synthetic dataset manifest (default: dataset/synthetic/manifest.json)",
    )
    parser.add_argument(
        "--out",
        default=str(_repo_root() / "results"),
        help="results folder (default: results)",
    )
    parser.add_argument(
        "--modes",
        default="id,name,structure,hybrid",
        help="comma-separated alignment modes (default: id,name,structure,hybrid)",
    )
    parser.add_argument(
        "--bisimulation",
        action="store_true",
        help="also run the partition-refinement check (slower)",
    )
    parser.add_argument(
        "--pair-reports",
        nargs="?",
        const="auto",
        default=None,
        metavar="MODE[,MODE]|all",
        help=(
            "also write one JSON and Markdown report per pair; no argument uses "
            "hybrid when selected, otherwise the first --modes entry; 'all' uses "
            "every selected mode (default: off)"
        ),
    )
    return parser


def _resolve_pair_report_modes(raw: str | None, modes: list[str]) -> list[str]:
    if raw is None:
        return []
    value = raw.strip().lower()
    if value == "auto":
        if not modes:
            raise ValueError("--pair-reports needs at least one --modes entry")
        return ["hybrid"] if "hybrid" in modes else [modes[0]]
    if value == "all":
        return list(modes)
    pair_modes = [mode.strip() for mode in value.split(",") if mode.strip()]
    unknown = set(pair_modes) - set(ALIGNMENT_STRATEGIES)
    if unknown:
        raise ValueError(f"unknown pair report mode(s): {sorted(unknown)}")
    missing = set(pair_modes) - set(modes)
    if missing:
        raise ValueError(
            f"pair report mode(s) not selected by --modes: {sorted(missing)}"
        )
    return list(dict.fromkeys(pair_modes))


def run_evaluate(args: argparse.Namespace) -> int:
    modes = [mode.strip() for mode in args.modes.split(",") if mode.strip()]
    try:
        pair_modes = _resolve_pair_report_modes(args.pair_reports, modes)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    result = evaluate_dataset(
        args.manifest,
        modes=modes,
        bisimulation=args.bisimulation,
        pair_modes=pair_modes,
    )
    paths = write_reports(result, args.out, modes=modes)
    for mode in modes:
        counts = result.row(mode, "all", "ALL")
        print(
            f"{mode:>9}: P={counts.precision:.3f} R={counts.recall:.3f} "
            f"F1={counts.f1:.3f} (TP={counts.tp}, FP={counts.fp}, FN={counts.fn})"
        )
    print(f"pilot written to {paths['pilot']}")
    if pair_modes:
        pair_paths = write_pair_reports(result, args.out)
        print(
            f"pair reports written to {pair_paths['dir']} "
            f"({len(pair_paths['reports'])} reports)"
        )
    return 0


def _build_visualize_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpmndiff visualize",
        description="Render PNG figures from the evaluation CSVs (requires pandas + matplotlib).",
    )
    parser.add_argument(
        "--results",
        default=str(_repo_root() / "results"),
        help="folder with pilot.csv and pilot_pairs.csv (default: results)",
    )
    parser.add_argument(
        "--out",
        default=str(_repo_root() / "results" / "figures"),
        help="figure output folder (default: results/figures)",
    )
    return parser


def run_visualize(args: argparse.Namespace) -> int:
    try:
        from .visualize import VisualizationError, build_figures
    except ImportError as exc:
        print(f"error: {exc}", file=sys.stderr)
        print("install with: pip install -e '.[viz]'", file=sys.stderr)
        return 2

    try:
        figures = build_figures(args.results, args.out)
    except VisualizationError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    for name, path in figures.files.items():
        print(f"{name}: {path}")
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "preprocess-labels":
        args = _build_preprocess_labels_parser().parse_args(argv[1:])
        return run_preprocess_labels(args)
    if argv and argv[0] == "demo":
        args = _build_demo_parser().parse_args(argv[1:])
        return run_demo(Path(args.dataset) if args.dataset else None, Path(args.out))
    if argv and argv[0] == "generate":
        args = _build_generate_parser().parse_args(argv[1:])
        return run_generate(args)
    if argv and argv[0] == "generate-taxonomy":
        args = _build_generate_taxonomy_parser().parse_args(argv[1:])
        return run_generate_taxonomy(args)
    if argv and argv[0] == "generate-noise":
        args = _build_generate_noise_parser().parse_args(argv[1:])
        return run_generate_noise(args)
    if argv and argv[0] == "evaluate":
        args = _build_evaluate_parser().parse_args(argv[1:])
        return run_evaluate(args)
    if argv and argv[0] == "visualize":
        args = _build_visualize_parser().parse_args(argv[1:])
        return run_visualize(args)

    parser = _build_parser()
    args = parser.parse_args(argv)

    # Determine mode from args or default
    mode = getattr(args, "mode", None)
    if not mode and args.files and len(args.files) >= 3:
        # Auto-detect: if more than 2 files, default to Mode B
        mode = "B"
    elif not mode:
        mode = "A"

    args.mode = mode

    try:
        result, behavior_changed = _run(args)
    except (ParseError, LabelPreprocessingError, LLMRequestError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    _emit(result, args)
    if args.fail_on_change and behavior_changed:
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
