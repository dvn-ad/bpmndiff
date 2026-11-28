# Pair evaluation: 58 / k2_newids

| Field | Value |
|---|---|
| Base diagram | 58 |
| Variant | k2_newids |
| k | 2 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `58/reference_k2.bpmn` |
| Variant path | `58/k2_newids.bpmn` |
| Ground truth | `58/k2_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 2 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| RENAME_NODE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| FLOW_CONDITION_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| RENAME_NODE | Enter the clinical record ID |
| FLOW_CONDITION_CHANGE | <exclusive gateway (XOR)> → Saves the Transaction |

## Diff report

### Pairwise comparison: reference_k2.bpmn vs k2_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 23 | 24 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\58\reference_k2.bpmn |
| Variant | bpmn | 23 | 24 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\58\k2_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 22 | 1 | 0 | 0 | 0 | 0 |

#### Edit script (2 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | RENAME_NODE | Enter the medical record ID | "Enter the medical record ID" -> "Enter the clinical record ID" (synonym) | no |
| 3. Sequence, flow, and branching | FLOW_CONDITION_CHANGE | <exclusive gateway (XOR)> -> Saves the Transaction | condition: "" -> "paymentStatus = 'Approved'" | no |

#### Behavioural verification

- Trace equivalence: **EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`

#### SESE fragments (69 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R10 | 3 | EQUIVALENT | (empty trace) |
| R23 | 5 | EQUIVALENT | (empty trace) |

#### Fusion verdict

**non_behavioral_rename**

- Element verdicts: `{'unchanged': 22, 'non_behavioral_rename': 1}`
- Operations: `{'RENAME_NODE': 1, 'FLOW_CONDITION_CHANGE': 1}`
- Needs review: False
