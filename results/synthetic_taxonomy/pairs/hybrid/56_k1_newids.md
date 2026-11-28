# Pair evaluation: 56 / k1_newids

| Field | Value |
|---|---|
| Base diagram | 56 |
| Variant | k1_newids |
| k | 1 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `56/reference_k1.bpmn` |
| Variant path | `56/k1_newids.bpmn` |
| Ground truth | `56/k1_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 4 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| INSERT_NODE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_FLOW | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| INSERT_NODE | Verify patient search criteria |
| DELETE_FLOW | Displays the query results to a table → <exclusive gateway (XOR)> |
| INSERT_FLOW | Displays the query results to a table → Verify patient search criteria |
| INSERT_FLOW | Verify patient search criteria → <exclusive gateway (XOR)> |

## Diff report

### Pairwise comparison: reference_k1.bpmn vs k1_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 11 | 11 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\56\reference_k1.bpmn |
| Variant | bpmn | 12 | 12 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\56\k1_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 11 | 0 | 0 | 0 | 1 | 0 |

#### Edit script (4 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | INSERT_NODE | Verify patient search criteria | added task | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | Displays the query results to a table -> <exclusive gateway (XOR)> | flow removed (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Displays the query results to a table -> Verify patient search criteria | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Verify patient search criteria -> <exclusive gateway (XOR)> | flow added (1x) | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (reference_only): `Wants Search for patient data information -> Displays the Search for patient data information form -> Enters the patient's name -> Selects a search button -> Queries the Patient database, -> Displays the query results to a table`
  - one model accepts this completed trace, the other does not

#### SESE fragments (23 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R11 | 5 | NOT EQUIVALENT | Queries the Patient database, -> Displays the query results to a table |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 11, 'structural_change': 1}`
- Operations: `{'INSERT_NODE': 1, 'DELETE_FLOW': 1, 'INSERT_FLOW': 2}`
- Needs review: False
