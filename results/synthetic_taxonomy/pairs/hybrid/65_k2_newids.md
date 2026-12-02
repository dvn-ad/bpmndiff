# Pair evaluation: 65 / k2_newids

| Field | Value |
|---|---|
| Base diagram | 65 |
| Variant | k2_newids |
| k | 2 |
| ID policy | newids |
| Scenario | new_ids |
| Alignment mode | hybrid |
| Reference | `65/reference_k2.bpmn` |
| Variant path | `65/k2_newids.bpmn` |
| Ground truth | `65/k2_newids.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 8 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| INSERT_FLOW | 3 | 3 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_FLOW | 3 | 3 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| REORDER | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DATA_CHANGE | 1 | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Mismatches

### False positives

_None._

### False negatives

_None._

## Ground truth operations

| Change type | Label / endpoints |
|---|---|
| DELETE_FLOW | <start event> → Wants to create an Emergency room Triage |
| DELETE_FLOW | Displays the Emergency room Triage form → Enters register number of a patient |
| DELETE_FLOW | Wants to create an Emergency room Triage → Displays the Emergency room Triage form |
| INSERT_FLOW | <start event> → Displays the Emergency room Triage form |
| INSERT_FLOW | Displays the Emergency room Triage form → Wants to create an Emergency room Triage |
| INSERT_FLOW | Wants to create an Emergency room Triage → Enters register number of a patient |
| REORDER | Wants to create an Emergency room Triage → Displays the Emergency room Triage form |
| DATA_CHANGE | Triage Assessment |

## Diff report

### Pairwise comparison: reference_k2.bpmn vs k2_newids.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 22 | 26 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\65\reference_k2.bpmn |
| Variant | bpmn | 22 | 26 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\65\k2_newids.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 22 | 0 | 0 | 0 | 0 | 0 |

#### Edit script (8 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 3. Sequence, flow, and branching | DELETE_FLOW | <start event> -> Wants to create an Emergency room Triage | flow removed (1x) | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | Displays the Emergency room Triage form -> Enters register number of a patient | flow removed (1x) | no |
| 3. Sequence, flow, and branching | DELETE_FLOW | Wants to create an Emergency room Triage -> Displays the Emergency room Triage form | flow removed (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | <start event> -> Displays the Emergency room Triage form | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Displays the Emergency room Triage form -> Wants to create an Emergency room Triage | flow added (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Wants to create an Emergency room Triage -> Enters register number of a patient | flow added (1x) | no |
| 3. Sequence, flow, and branching | REORDER | ? | execution order swapped between "Wants to create an Emergency room Triage" and "Displays the Emergency room Triage form" | no |
| 5. Data and cross-pool communication | DATA_CHANGE | Triage Assessment | data object added: "Triage Assessment" | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (variant_only): `Displays the Emergency room Triage form -> Wants to create an Emergency room Triage -> Enters register number of a patient -> Sreads the Registration database -> Displays patient information -> Selects the condition button -> Bad -> Selects the save button -> Invisible Task`
  - only this model can execute the differing task and still complete

#### SESE fragments (58 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R05 | 3 | NOT EQUIVALENT | Displays the Emergency room Triage form -> Wants to create an Emergency room Triage -> Enters register number of a patient |
| R06 | 3 | NOT EQUIVALENT | Displays the Emergency room Triage form -> Wants to create an Emergency room Triage |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 22}`
- Operations: `{'DELETE_FLOW': 3, 'INSERT_FLOW': 3, 'REORDER': 1, 'DATA_CHANGE': 1}`
- Needs review: False
