# Synthetic test: reference vs k2_keep

- Base dataset: `58`
- Mutations: **k=2** · ID policy: **keep**
- Injected changes: marker_change, move_lane
- Reference: `58/reference.bpmn`
- Variant: `58/k2_keep.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 | 2 | 2 | True | non_behavioral_swimlane_change |
| name | 2 | 25 | 0 | 0.074 | 1.000 | 0.138 | 27 | 2 | True | structural_change_non_behavioral |
| structure | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 | 2 | 2 | True | non_behavioral_swimlane_change |
| hybrid | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 | 2 | 2 | True | non_behavioral_swimlane_change |

## Operations — id

### Ground truth
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`

### Detected
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`

## Operations — name

### Ground truth
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`

### Detected
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Enters the transaction code, transaction type, quantity`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Transaction`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Transaction`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Selects a save button`
- **FP** — `INSERT_FLOW: <start event> -> Wants to make a general patient payment`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Prints the transaction to the printer -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Reads the Transaction Master database -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the Transaction -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects a save button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects an add button -> <exclusive gateway (XOR)>`

## Operations — structure

### Ground truth
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`

### Detected
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`

## Operations — hybrid

### Ground truth
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`

### Detected
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **TP** — `MOVE_LANE: Displays it to the table`
