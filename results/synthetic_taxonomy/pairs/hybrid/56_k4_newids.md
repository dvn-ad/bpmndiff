# Pair evaluation: 56 / k4_newids

| Field | Value |
|---|---|
| Base diagram | 56 |
| Variant | k4_newids |
| k | 4 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `56/reference_k4.bpmn` |
| Variant path | `56/k4_newids.bpmn` |
| Ground truth | `56/k4_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 16 | 0 | 0 | 16 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| INSERT_NODE | 3 | 3 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_LANE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | 6 | 6 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_FLOW | 3 | 3 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| PARALLELIZE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| EXTRACT_SUBPROCESS | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MESSAGE_FLOW_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| INSERT_NODE | Patient search complete |
| INSERT_NODE | Start patient search |
| INSERT_NODE | Retrieve patient search results |
| DELETE_LANE | Patient Records |
| DELETE_FLOW | <start event> → Wants Search for patient data information |
| DELETE_FLOW | Displays the Search for patient data information form → Enters the patient's name |
| DELETE_FLOW | Wants Search for patient data information → Displays the Search for patient data information form |
| INSERT_FLOW | <start event> → Start patient search |
| INSERT_FLOW | Displays the Search for patient data information form → Patient search complete |
| INSERT_FLOW | Patient search complete → Enters the patient's name |
| INSERT_FLOW | Start patient search → Displays the Search for patient data information form |
| INSERT_FLOW | Start patient search → Wants Search for patient data information |
| INSERT_FLOW | Wants Search for patient data information → Patient search complete |
| PARALLELIZE | Wants Search for patient data information ↔ Displays the Search for patient data information form |
| EXTRACT_SUBPROCESS | Retrieve patient search results |
| MESSAGE_FLOW_CHANGE | Patient search request |

## Diff report

### Pairwise comparison: reference_k4.bpmn vs k4_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 11 | 11 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\56\reference_k4.bpmn |
| Variant | bpmn | 14 | 14 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\56\k4_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 11 | 0 | 0 | 0 | 3 | 0 |

#### Edit script (16 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | INSERT_NODE | Patient search complete | added parallel gateway (AND) | no |
| 1. Steps (tasks and events) | INSERT_NODE | Start patient search | added parallel gateway (AND) | no |
| 1. Steps (tasks and events) | INSERT_NODE | Retrieve patient search results | added subprocess | no |
| 2. Actors (lanes and pools) | DELETE_LANE | Patient Records | lane removed: "Patient Records" | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | <start event> -> Wants Search for patient data information | flow removed (1x) | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | Displays the Search for patient data information form -> Enters the patient's name | flow removed (1x) | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | Wants Search for patient data information -> Displays the Search for patient data information form | flow removed (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | <start event> -> Start patient search | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Displays the Search for patient data information form -> Patient search complete | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Patient search complete -> Enters the patient's name | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Start patient search -> Displays the Search for patient data information form | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Start patient search -> Wants Search for patient data information | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Wants Search for patient data information -> Patient search complete | flow added (1x) | no |
| 3. Sequence, flow, and branching | PARALLELIZE | ? | "Wants Search for patient data information" and "Displays the Search for patient data information form" made parallel via AND gateway | no |
| 4. Sub-process structure | EXTRACT_SUBPROCESS | ? | elements ['Displays the query results to a table', 'Queries the Patient database,'] extracted into sub-process "Retrieve patient search results" | no |
| 5. Data and cross-pool communication | MESSAGE_FLOW_CHANGE | Patient search request | message flow added: "Patient search request" | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (variant_only): `Displays the Search for patient data information form -> Wants Search for patient data information -> Enters the patient's name -> Selects a search button -> Invisible Task`
  - only this model can execute the differing task and still complete

#### SESE fragments (23 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R00 | 2 | EQUIVALENT | (empty trace) |
| R05 | 3 | NOT EQUIVALENT | Displays the Search for patient data information form -> Wants Search for patient data information -> Enters the patient's name |
| R07 | 3 | NOT EQUIVALENT | Displays the Search for patient data information form -> Wants Search for patient data information |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 11, 'structural_change': 3}`
- Operations: `{'INSERT_NODE': 3, 'DELETE_LANE': 1, 'DELETE_FLOW': 3, 'INSERT_FLOW': 6, 'PARALLELIZE': 1, 'EXTRACT_SUBPROCESS': 1, 'MESSAGE_FLOW_CHANGE': 1}`
- Needs review: False
