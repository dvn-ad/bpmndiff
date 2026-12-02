# Pair evaluation: 57 / k2_newids

| Field | Value |
|---|---|
| Base diagram | 57 |
| Variant | k2_newids |
| k | 2 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `57/reference_k2.bpmn` |
| Variant path | `57/k2_newids.bpmn` |
| Ground truth | `57/k2_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 2 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| RENAME_LANE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_LANE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| INSERT_LANE | Room Coordinator |
| RENAME_LANE | Front Office |

## Diff report

### Pairwise comparison: reference_k2.bpmn vs k2_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 8 | 7 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\57\reference_k2.bpmn |
| Variant | bpmn | 8 | 7 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\57\k2_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 8 | 0 | 0 | 0 | 0 | 0 |

#### Edit script (2 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 2. Actors (lanes and pools) | INSERT_LANE | Room Coordinator | lane added: "Room Coordinator" | no |
| 2. Actors (lanes and pools) | RENAME_LANE | FO | "FO" -> "Front Office" | no |

#### Behavioural verification

- Trace equivalence: **EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`

#### SESE fragments (28 regions)

_No affected region._

#### Fusion verdict

**non_behavioral_rename**

- Element verdicts: `{'unchanged': 8}`
- Operations: `{'INSERT_LANE': 1, 'RENAME_LANE': 1}`
- Needs review: False
