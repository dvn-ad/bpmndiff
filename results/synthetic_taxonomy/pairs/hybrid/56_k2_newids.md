# Pair evaluation: 56 / k2_newids

| Field | Value |
|---|---|
| Base diagram | 56 |
| Variant | k2_newids |
| k | 2 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `56/reference_k2.bpmn` |
| Variant path | `56/k2_newids.bpmn` |
| Ground truth | `56/k2_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 2 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| BOUNDARY_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MOVE_LANE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| BOUNDARY_CHANGE | Patient search deadline reached |
| MOVE_LANE | Enters the patient's name |

## Diff report

### Pairwise comparison: reference_k2.bpmn vs k2_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 12 | 11 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\56\reference_k2.bpmn |
| Variant | bpmn | 12 | 11 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\56\k2_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 12 | 0 | 0 | 0 | 0 | 0 |

#### Edit script (2 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | BOUNDARY_CHANGE | Patient search deadline reached | attached: "Id_1164e919-3f27-4d09-9a69-2a33a2e98847" -> "Id_236097a2f127d42d", interrupting: True -> False | no |
| 2. Actors (lanes and pools) | MOVE_LANE | Enters the patient's name | Enters the patient's name: "FO" -> "System" | no |

#### Behavioural verification

- Trace equivalence: **EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`

#### SESE fragments (18 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R-root | 12 | EQUIVALENT | (empty trace) |

#### Fusion verdict

**non_behavioral_swimlane_change**

- Element verdicts: `{'unchanged': 12}`
- Operations: `{'BOUNDARY_CHANGE': 1, 'MOVE_LANE': 1}`
- Needs review: False
