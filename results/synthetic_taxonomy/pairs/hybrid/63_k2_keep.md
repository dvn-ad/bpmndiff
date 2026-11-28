# Pair evaluation: 63 / k2_keep

| Field | Value |
|---|---|
| Base diagram | 63 |
| Variant | k2_keep |
| k | 2 |
| ID policy | keep |
| Scenario | keep_ids |
| Alignment mode | hybrid |
| Reference | `63/reference_k2.bpmn` |
| Variant path | `63/k2_keep.bpmn` |
| Ground truth | `63/k2_keep.groundtruth.json` |

## Metrics

| TP | FP | FN | Support | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 2 | 1.000 | 1.000 | 1.000 |

### Per change type

| Change type | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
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
| DELETE_FLOW | Queries database → Displays the query result |
| INSERT_FLOW | Wants to Update Patient Information → Displays form of Updates Patient Information |

## Diff report

### Pairwise comparison: reference_k2.bpmn vs k2_keep.bpmn

| Model | Format | Nodes | Flows | Source |
|---|---|---|---|---|
| Reference | bpmn | 13 | 13 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\63\reference_k2.bpmn |
| Variant | bpmn | 13 | 13 | C:\Users\User\Documents\Kuliah\Semester 5\Sistem Enterprise\bpmndiff\dataset\synthetic_taxonomy\63\k2_keep.bpmn |

#### Alignment Summary

| Identical | Synonym | Meaning Changed | Deleted | Inserted | Needs Review |
|---|---|---|---|---|---|
| 13 | 0 | 0 | 0 | 0 | 0 |

#### Edit script (2 operations)

| Category | Operation | Element | Detail | Review |
|---|---|---|---|---|
| 3. Sequence, flow, and branching | DELETE_FLOW | Queries database -> Displays the query result | flow removed (1x) | no |
| 3. Sequence, flow, and branching | INSERT_FLOW | Wants to Update Patient Information -> Displays form of Updates Patient Information | flow added (1x) | no |

#### Behavioural verification

- Trace equivalence: **NOT EQUIVALENT**
- Method: `trace_equivalence (tau-closure + subset construction)`
- Counterexample (reference_only): `Wants to Update Patient Information -> Displays form of Updates Patient Information -> Enters the medical record ID number -> Queries database -> Displays the query result -> Enter an update information -> Select an update button -> Invisible Task`
  - only this model can complete the trace

#### SESE fragments (46 regions)

| Region | Nodes | Behaviour | Counterexample |
|---|---|---|---|
| R01 | 2 | NOT EQUIVALENT | Displays the query result -> Queries database |
| R04 | 2 | EQUIVALENT | (empty trace) |

#### Fusion verdict

**behavioral_change**

- Element verdicts: `{'unchanged': 13}`
- Operations: `{'DELETE_FLOW': 1, 'INSERT_FLOW': 1}`
- Needs review: False
