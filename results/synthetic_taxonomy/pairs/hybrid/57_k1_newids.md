# Pair evaluation: 57 / k1_newids

| Field | Value |
|---|---|
| Base diagram | 57 |
| Variant | k1_newids |
| k | 1 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `57/reference_k1.bpmn` |
| Variant path | `57/k1_newids.bpmn` |
| Ground truth | `57/k1_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 2 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| DELETE_NODE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| DELETE_NODE | Selects the room category |
| INSERT_FLOW | Displays the Looking for room data form → Queries to the Rooms database |

## Diff report

### Pairwise comparison: reference_k1.bpmn vs k1_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 8 | 7 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\57\reference_k1.bpmn |
| Variant | bpmn | 7 | 6 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\57\k1_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 7 | 0 | 0 | 1 | 0 | 0 |

#### Edit script (2 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | DELETE_NODE | Selects the room category | removed task | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Displays the Looking for room data form -> Queries to the Rooms database | flow added (1x) | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (variant_only): `Wants Looking for room data -> Reads the Room database -> Displays the Looking for room data form -> Queries to the Rooms database -> Displays the query results to a table`
  - only this model can execute the differing task and still complete

#### SESE fragments (28 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R08 | 3 | NOT EQUIVALENT | Displays the Looking for room data form -> Queries to the Rooms database |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 7, 'structural_change': 1}`
- Operations: `{'DELETE_NODE': 1, 'INSERT_FLOW': 1}`
- Needs review: False
