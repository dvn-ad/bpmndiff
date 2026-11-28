# Synthetic test: reference vs k2_keep

- Base dataset: `63`
- Mutations: **k=2** · ID policy: **keep**
- Injected changes: node_type_change, rename_node
- Reference: `63/reference.bpmn`
- Variant: `63/k2_keep.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 | 2 | 2 | True | non_behavioral_rename |
| name | 2 | 15 | 0 | 0.118 | 1.000 | 0.210 | 17 | 2 | True | structural_change_non_behavioral |
| structure | 2 | 8 | 0 | 0.200 | 1.000 | 0.333 | 10 | 2 | True | structural_change_non_behavioral |
| hybrid | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 | 2 | 2 | True | non_behavioral_rename |

## Operations — id

### Ground truth
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`

### Detected
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`

## Operations — name

### Ground truth
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`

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
- **TP** — `RENAME_NODE: Enters the financial record ID number`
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
- **TP** — `RENAME_NODE: Enters the financial record ID number`

### Detected
- **FP** — `DELETE_NODE: Saves the Patient information`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Saves the Patient information`
- **FP** — `INSERT_NODE: Invisible Task`
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Patient information`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the Patient information -> <exclusive gateway (XOR)>`

## Operations — hybrid

### Ground truth
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`

### Detected
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`
