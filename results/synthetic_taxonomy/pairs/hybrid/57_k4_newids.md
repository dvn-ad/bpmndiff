# Pair evaluation: 57 / k4_newids

| Field | Value |
|---|---|
| Base diagram | 57 |
| Variant | k4_newids |
| k | 4 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `57/reference_k4.bpmn` |
| Variant path | `57/k4_newids.bpmn` |
| Ground truth | `57/k4_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 13 | 0 | 0 | 13 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| INSERT_NODE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_NODE | 3 | 3 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | 5 | 5 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_FLOW | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| SEQUENTIALIZE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INLINE_SUBPROCESS | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DATA_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| DELETE_NODE | Room search complete |
| DELETE_NODE | Start room search |
| DELETE_NODE | Retrieve room availability |
| INSERT_NODE | Capture room requirements |
| DELETE_FLOW | Displays the Looking for room data form → Selects the room category |
| INSERT_FLOW | Capture room requirements → Selects the room category |
| INSERT_FLOW | Displays the Looking for room data form → Capture room requirements |
| INSERT_FLOW | Displays the query results to a table → <end event> |
| INSERT_FLOW | Queries to the Rooms database → Displays the query results to a table |
| INSERT_FLOW | Selects the room category → Queries to the Rooms database |
| SEQUENTIALIZE | Queries to the Rooms database ↔ Displays the query results to a table |
| INLINE_SUBPROCESS | Wants Looking for room data / Reads the Room database |
| DATA_CHANGE | Room Search Request |

## Diff report

### Pairwise comparison: reference_k4.bpmn vs k4_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 11 | 10 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\57\reference_k4.bpmn |
| Variant | bpmn | 9 | 8 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\57\k4_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 8 | 0 | 0 | 3 | 1 | 0 |

#### Edit script (13 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | DELETE_NODE | Room search complete | removed parallel gateway (AND) | no |
| 1. Steps (tasks and events) | DELETE_NODE | Start room search | removed parallel gateway (AND) | no |
| 1. Steps (tasks and events) | DELETE_NODE | Retrieve room availability | removed subprocess | no |
| 1. Steps (tasks and events) | INSERT_NODE | Capture room requirements | added task | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | Displays the Looking for room data form -> Selects the room category | flow removed (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Capture room requirements -> Selects the room category | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Displays the Looking for room data form -> Capture room requirements | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Displays the query results to a table -> <end event> | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Queries to the Rooms database -> Displays the query results to a table | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Selects the room category -> Queries to the Rooms database | flow added (1x) | no |
| 3. Sequence, flow, and branching | SEQUENTIALIZE | ? | "Queries to the Rooms database" and "Displays the query results to a table" made sequential from parallel | no |
| 4. Sub-process structure | INLINE_SUBPROCESS | ? | sub-process "Retrieve room availability" inlined into root tasks ['Reads the Room database', 'Wants Looking for room data'] | no |
| 5. Data and cross-pool communication | DATA_CHANGE | Room Search Request | data object added: "Room Search Request" | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (variant_only): `Wants Looking for room data -> Reads the Room database -> Displays the Looking for room data form -> Capture room requirements -> Selects the room category -> Queries to the Rooms database -> Displays the query results to a table`
  - only this model can execute the differing task and still complete

#### SESE fragments (17 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R-root | 11 | NOT EQUIVALENT | Wants Looking for room data -> Reads the Room database -> Displays the Looking for room data form -> Capture room requirements -> Selects the room category -> Queries to the Rooms database -> Displays the query results to a table |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 8, 'structural_change': 4}`
- Operations: `{'DELETE_NODE': 3, 'INSERT_NODE': 1, 'DELETE_FLOW': 1, 'INSERT_FLOW': 5, 'SEQUENTIALIZE': 1, 'INLINE_SUBPROCESS': 1, 'DATA_CHANGE': 1}`
- Needs review: False
