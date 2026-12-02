# Pair evaluation: 63 / k4_newids

| Field | Value |
|---|---|
| Base diagram | 63 |
| Variant | k4_newids |
| k | 4 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `63/reference_k4.bpmn` |
| Variant path | `63/k4_newids.bpmn` |
| Ground truth | `63/k4_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 5 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| DELETE_NODE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MARKER_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_LANE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| GATEWAY_TYPE_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| DELETE_NODE | Queries database |
| MARKER_CHANGE | Enters the medical record ID number |
| INSERT_LANE | Medical Records Clerk |
| GATEWAY_TYPE_CHANGE | <parallel gateway (AND)> |
| INSERT_FLOW | Enters the medical record ID number → Displays the query result |

## Diff report

### Pairwise comparison: reference_k4.bpmn vs k4_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 13 | 13 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\63\reference_k4.bpmn |
| Variant | bpmn | 12 | 12 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\63\k4_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 12 | 0 | 0 | 1 | 0 | 0 |

#### Edit script (5 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | DELETE_NODE | Queries database | removed task | no |
| 1. Steps (tasks and events) | MARKER_CHANGE | Enters the medical record ID number | marker: "none" -> "loop" | no |
| 2. Actors (lanes and pools) | INSERT_LANE | Medical Records Clerk | lane added: "Medical Records Clerk" | no |
| 3. Sequence, flow, and branching | GATEWAY_TYPE_CHANGE | <exclusive gateway (XOR)> | XOR -> AND | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Enters the medical record ID number -> Displays the query result | flow added (1x) | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (variant_only): `Wants to Update Patient Information -> Displays form of Updates Patient Information -> Enters the medical record ID number -> Displays the query result -> Enter an update information -> Select an update button -> Invisible Task`
  - only this model can execute the differing task and still complete

#### SESE fragments (46 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R02 | 2 | EQUIVALENT | (empty trace) |
| R07 | 3 | NOT EQUIVALENT | Enters the medical record ID number -> Displays the query result |
| R23 | 5 | EQUIVALENT | (empty trace) |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 12, 'structural_change': 1}`
- Operations: `{'DELETE_NODE': 1, 'MARKER_CHANGE': 1, 'INSERT_LANE': 1, 'GATEWAY_TYPE_CHANGE': 1, 'INSERT_FLOW': 1}`
- Needs review: False
