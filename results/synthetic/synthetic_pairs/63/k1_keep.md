# Synthetic test: reference vs k1_keep

- Base dataset: `63`
- Mutations: **k=1** · ID policy: **keep**
- Injected changes: node_type_change
- Reference: `63/reference.bpmn`
- Variant: `63/k1_keep.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 | 1 | 1 | True | unchanged |
| name | 1 | 15 | 0 | 0.062 | 1.000 | 0.118 | 16 | 1 | True | structural_change_non_behavioral |
| structure | 1 | 8 | 0 | 0.111 | 1.000 | 0.200 | 9 | 1 | True | structural_change_non_behavioral |
| hybrid | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 | 1 | 1 | True | unchanged |

## Operations — id

### Ground truth
- **TP** — `NODE_TYPE_CHANGE: Queries database`

### Detected
- **TP** — `NODE_TYPE_CHANGE: Queries database`

## Operations — name

### Ground truth
- **TP** — `NODE_TYPE_CHANGE: Queries database`

### Detected
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Patient information`
- **FP** — `INSERT_FLOW: <start event> -> Wants to Update Patient Information`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the Patient information -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Select an update button -> <exclusive gateway (XOR)>`

## Operations — structure

### Ground truth
- **TP** — `NODE_TYPE_CHANGE: Queries database`

### Detected
- **FP** — `DELETE_NODE: Saves the Patient information`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Saves the Patient information`
- **FP** — `INSERT_NODE: Invisible Task`
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Patient information`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the Patient information -> <exclusive gateway (XOR)>`

## Operations — hybrid

### Ground truth
- **TP** — `NODE_TYPE_CHANGE: Queries database`

### Detected
- **TP** — `NODE_TYPE_CHANGE: Queries database`
