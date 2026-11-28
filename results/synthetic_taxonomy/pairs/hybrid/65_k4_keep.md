# Pair evaluation: 65 / k4_keep

| Field | Value |
|---|---|
| Base diagram | 65 |
| Variant | k4_keep |
| k | 4 |
| ID policy | keep |
| Scenario | keep_ids |
| Alignment mode | hybrid |
| Reference | `65/reference_k4.bpmn` |
| Variant path | `65/k4_keep.bpmn` |
| Ground truth | `65/k4_keep.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 4 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| BOUNDARY_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| RENAME_LANE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_FLOW | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| BOUNDARY_CHANGE | Triage response deadline reached |
| RENAME_LANE | Emergency Desk |
| DELETE_FLOW | <exclusive gateway (XOR)> → Displays the message "data not found". |
| INSERT_FLOW | Selects the condition button → <exclusive gateway (XOR)> |

## Diff report

### Pairwise comparison: reference_k4.bpmn vs k4_keep.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 23 | 26 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\65\reference_k4.bpmn |
| Variant | bpmn | 23 | 26 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\65\k4_keep.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 23 | 0 | 0 | 0 | 0 | 0 |

#### Edit script (4 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 1. Steps (tasks and events) | BOUNDARY_CHANGE | Triage response deadline reached | attached: "Id_082521f7-2373-493e-b116-ed46f8443646" -> "Id_082521f7-2373-493e-b116-ed46f8443646", interrupting: True -> False | no |
| 2. Actors (lanes and pools) | RENAME_LANE | ED | "ED" -> "Emergency Desk" | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | <exclusive gateway (XOR)> -> Displays the message "data not found". | flow removed (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Selects the condition button -> <exclusive gateway (XOR)> | flow added (1x) | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (reference_only): `Wants to create an Emergency room Triage -> Displays the Emergency room Triage form -> Enters register number of a patient -> Sreads the Registration database -> Displays the message "data not found". -> Selects the condition button -> Bad -> Selects the save button -> Invisible Task`
  - only this model can execute the differing task and still complete

#### SESE fragments (49 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R-root | 23 | NOT EQUIVALENT | Wants to create an Emergency room Triage -> Displays the Emergency room Triage form -> Enters register number of a patient -> Sreads the Registration database -> Displays the message "data not found". -> Selects the condition button -> Bad -> Selects the save button -> Invisible Task |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 22, 'behavioral_change': 1}`
- Operations: `{'BOUNDARY_CHANGE': 1, 'RENAME_LANE': 1, 'DELETE_FLOW': 1, 'INSERT_FLOW': 1}`
- Needs review: False
