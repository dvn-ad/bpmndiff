# Pair evaluation: 58 / k4_newids

| Field | Value |
|---|---|
| Base diagram | 58 |
| Variant | k4_newids |
| k | 4 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `58/reference_k4.bpmn` |
| Variant path | `58/k4_newids.bpmn` |
| Ground truth | `58/k4_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 5 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| DELETE_NODE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| RENAME_NODE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MOVE_LANE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| FLOW_CONDITION_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| DELETE_NODE | Displays the query results |
| RENAME_NODE | Displays it to the table after verification |
| MOVE_LANE | Enter the medical record ID |
| FLOW_CONDITION_CHANGE | <exclusive gateway (XOR)> → Saves the Transaction |
| INSERT_FLOW | Reads the Patient and Registration Database → Chooses the type of payment |

## Diff report

### Pairwise comparison: reference_k4.bpmn vs k4_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 23 | 24 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\58\reference_k4.bpmn |
| Variant | bpmn | 22 | 23 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\58\k4_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 21 | 1 | 0 | 1 | 0 | 0 |

#### Edit script (5 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | DELETE_NODE | Displays the query results | removed task | no |
| 1. Steps (tasks and events) | RENAME_NODE | Displays it to the table | "Displays it to the table" -> "Displays it to the table after verification" (synonym) | no |
| 2. Actors (lanes and pools) | MOVE_LANE | Enter the medical record ID | Enter the medical record ID: "Cashier" -> "System" | no |
| 3. Sequence, flow, and branching | FLOW_CONDITION_CHANGE | <exclusive gateway (XOR)> -> Saves the Transaction | condition: "" -> "paymentStatus = 'Approved'" | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Reads the Patient and Registration Database -> Chooses the type of payment | flow added (1x) | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (variant_only): `Wants to make a general patient payment -> Displays a general patient payment form -> Enter the medical record ID -> Reads the Patient and Registration Database -> Chooses the type of payment -> Reads the Transaction Master database -> Enters the transaction code, transaction type, quantity -> Displays the price -> Adds it to the list -> Displays it to the table -> Selects an add button -> Selects a save button -> Saves the Transaction`
  - only this model can execute the differing task and still complete

#### SESE fragments (69 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R12 | 3 | NOT EQUIVALENT | Reads the Patient and Registration Database -> Chooses the type of payment |
| R23 | 5 | EQUIVALENT | (empty trace) |
| R32 | 8 | skipped | (empty trace) |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 21, 'behavioral_change': 1, 'structural_change': 1}`
- Operations: `{'DELETE_NODE': 1, 'RENAME_NODE': 1, 'MOVE_LANE': 1, 'FLOW_CONDITION_CHANGE': 1, 'INSERT_FLOW': 1}`
- Needs review: False
