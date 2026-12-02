# Evaluation Harness — pilot

Dataset: `bpmndiff-taxonomy-synthetic-v1` · 5 bases · 30 pairs

Metrics are operation-level: a prediction matches ground truth when the canonical change type and the element/endpoints identity agree.

## Overall by mode and scenario

| Mode | Scenario | TP | FP | FN | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| id | keep_ids | 68 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| id | new_ids | 38 | 686 | 30 | 0.052 | 0.559 | 0.096 |
| id | all | 106 | 686 | 30 | 0.134 | 0.779 | 0.228 |
| name | keep_ids | 61 | 294 | 7 | 0.172 | 0.897 | 0.288 |
| name | new_ids | 61 | 298 | 7 | 0.170 | 0.897 | 0.286 |
| name | all | 122 | 592 | 14 | 0.171 | 0.897 | 0.287 |
| structure | keep_ids | 42 | 388 | 26 | 0.098 | 0.618 | 0.169 |
| structure | new_ids | 42 | 388 | 26 | 0.098 | 0.618 | 0.169 |
| structure | all | 84 | 776 | 52 | 0.098 | 0.618 | 0.169 |
| hybrid | keep_ids | 68 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| hybrid | new_ids | 68 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| hybrid | all | 136 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## Per change type (all scenarios)

| Change type | Mode | Support | TP | FP | FN | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| INSERT_NODE | id | 10 | 10 | 230 | 0 | 0.042 | 1.000 | 0.080 |
| INSERT_NODE | name | 10 | 10 | 144 | 0 | 0.065 | 1.000 | 0.122 |
| INSERT_NODE | structure | 10 | 10 | 252 | 0 | 0.038 | 1.000 | 0.074 |
| INSERT_NODE | hybrid | 10 | 10 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_NODE | id | 12 | 12 | 230 | 0 | 0.050 | 1.000 | 0.094 |
| DELETE_NODE | name | 12 | 12 | 144 | 0 | 0.077 | 1.000 | 0.143 |
| DELETE_NODE | structure | 12 | 12 | 252 | 0 | 0.045 | 1.000 | 0.087 |
| DELETE_NODE | hybrid | 12 | 12 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| RENAME_NODE | id | 6 | 3 | 0 | 3 | 1.000 | 0.500 | 0.667 |
| RENAME_NODE | name | 6 | 6 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| RENAME_NODE | structure | 6 | 4 | 4 | 2 | 0.500 | 0.667 | 0.571 |
| RENAME_NODE | hybrid | 6 | 6 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| NODE_TYPE_CHANGE | id | 2 | 1 | 0 | 1 | 1.000 | 0.500 | 0.667 |
| NODE_TYPE_CHANGE | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| NODE_TYPE_CHANGE | structure | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| NODE_TYPE_CHANGE | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MARKER_CHANGE | id | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| MARKER_CHANGE | name | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MARKER_CHANGE | structure | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| MARKER_CHANGE | hybrid | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| BOUNDARY_CHANGE | id | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| BOUNDARY_CHANGE | name | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| BOUNDARY_CHANGE | structure | 4 | 0 | 0 | 4 | 0.000 | 0.000 | 0.000 |
| BOUNDARY_CHANGE | hybrid | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MOVE_LANE | id | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| MOVE_LANE | name | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MOVE_LANE | structure | 4 | 2 | 4 | 2 | 0.333 | 0.500 | 0.400 |
| MOVE_LANE | hybrid | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| RENAME_LANE | id | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| RENAME_LANE | name | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| RENAME_LANE | structure | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| RENAME_LANE | hybrid | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_LANE | id | 4 | 4 | 2 | 0 | 0.667 | 1.000 | 0.800 |
| INSERT_LANE | name | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_LANE | structure | 4 | 4 | 2 | 0 | 0.667 | 1.000 | 0.800 |
| INSERT_LANE | hybrid | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_LANE | id | 2 | 2 | 2 | 0 | 0.500 | 1.000 | 0.667 |
| DELETE_LANE | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_LANE | structure | 2 | 2 | 2 | 0 | 0.500 | 1.000 | 0.667 |
| DELETE_LANE | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| GATEWAY_TYPE_CHANGE | id | 2 | 1 | 0 | 1 | 1.000 | 0.500 | 0.667 |
| GATEWAY_TYPE_CHANGE | name | 2 | 0 | 0 | 2 | 0.000 | 0.000 | 0.000 |
| GATEWAY_TYPE_CHANGE | structure | 2 | 0 | 0 | 2 | 0.000 | 0.000 | 0.000 |
| GATEWAY_TYPE_CHANGE | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INSERT_FLOW | id | 42 | 42 | 222 | 0 | 0.159 | 1.000 | 0.275 |
| INSERT_FLOW | name | 42 | 42 | 302 | 0 | 0.122 | 1.000 | 0.218 |
| INSERT_FLOW | structure | 42 | 36 | 260 | 6 | 0.122 | 0.857 | 0.213 |
| INSERT_FLOW | hybrid | 42 | 42 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DELETE_FLOW | id | 20 | 10 | 0 | 10 | 1.000 | 0.500 | 0.667 |
| DELETE_FLOW | name | 20 | 12 | 2 | 8 | 0.857 | 0.600 | 0.706 |
| DELETE_FLOW | structure | 20 | 0 | 0 | 20 | 0.000 | 0.000 | 0.000 |
| DELETE_FLOW | hybrid | 20 | 20 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| FLOW_CONDITION_CHANGE | id | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| FLOW_CONDITION_CHANGE | name | 4 | 0 | 0 | 4 | 0.000 | 0.000 | 0.000 |
| FLOW_CONDITION_CHANGE | structure | 4 | 2 | 0 | 2 | 1.000 | 0.500 | 0.667 |
| FLOW_CONDITION_CHANGE | hybrid | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| REORDER | id | 2 | 1 | 0 | 1 | 1.000 | 0.500 | 0.667 |
| REORDER | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| REORDER | structure | 2 | 0 | 0 | 2 | 0.000 | 0.000 | 0.000 |
| REORDER | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| PARALLELIZE | id | 2 | 1 | 0 | 1 | 1.000 | 0.500 | 0.667 |
| PARALLELIZE | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| PARALLELIZE | structure | 2 | 0 | 0 | 2 | 0.000 | 0.000 | 0.000 |
| PARALLELIZE | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| SEQUENTIALIZE | id | 2 | 1 | 0 | 1 | 1.000 | 0.500 | 0.667 |
| SEQUENTIALIZE | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| SEQUENTIALIZE | structure | 2 | 0 | 0 | 2 | 0.000 | 0.000 | 0.000 |
| SEQUENTIALIZE | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| EXTRACT_SUBPROCESS | id | 2 | 1 | 0 | 1 | 1.000 | 0.500 | 0.667 |
| EXTRACT_SUBPROCESS | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| EXTRACT_SUBPROCESS | structure | 2 | 0 | 0 | 2 | 0.000 | 0.000 | 0.000 |
| EXTRACT_SUBPROCESS | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INLINE_SUBPROCESS | id | 2 | 1 | 0 | 1 | 1.000 | 0.500 | 0.667 |
| INLINE_SUBPROCESS | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| INLINE_SUBPROCESS | structure | 2 | 0 | 0 | 2 | 0.000 | 0.000 | 0.000 |
| INLINE_SUBPROCESS | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MESSAGE_FLOW_CHANGE | id | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MESSAGE_FLOW_CHANGE | name | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MESSAGE_FLOW_CHANGE | structure | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| MESSAGE_FLOW_CHANGE | hybrid | 2 | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DATA_CHANGE | id | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DATA_CHANGE | name | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DATA_CHANGE | structure | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| DATA_CHANGE | hybrid | 4 | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 |

## ID-regeneration effect

The `new_ids` scenario regenerates every XML ID while keeping the model semantics and the injected mutations identical to `keep_ids`. The gap between the two scenarios isolates identifier dependence.

- **id**: keep 1.000 → new IDs 0.096 (Δ -0.904)
- **name**: keep 0.288 → new IDs 0.286 (Δ -0.003)
- **structure**: keep 0.169 → new IDs 0.169 (Δ +0.000)
- **hybrid**: keep 1.000 → new IDs 1.000 (Δ +0.000)
