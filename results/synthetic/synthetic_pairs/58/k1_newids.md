# Synthetic test: reference vs k1_newids

- Base dataset: `58`
- Mutations: **k=1** · ID policy: **newids**
- Injected changes: marker_change
- Reference: `58/reference.bpmn`
- Variant: `58/k1_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 0 | 70 | 1 | 0.000 | 0.000 | 0.000 | 70 | 1 | True | structural_change_non_behavioral |
| name | 1 | 27 | 0 | 0.036 | 1.000 | 0.069 | 28 | 1 | True | structural_change_non_behavioral |
| structure | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 | 1 | 1 | True | unchanged |
| hybrid | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 | 1 | 1 | True | unchanged |

## Operations — id

### Ground truth
- **FN** — `MARKER_CHANGE: Enter the medical record ID`

### Detected
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Enter the medical record ID`
- **FP** — `DELETE_NODE: Displays it to the table`
- **FP** — `DELETE_NODE: Displays the query results`
- **FP** — `DELETE_NODE: Chooses the type of payment`
- **FP** — `DELETE_NODE: Saves the Transaction`
- **FP** — `DELETE_NODE: Selects a save button`
- **FP** — `DELETE_NODE: Selects an add button`
- **FP** — `DELETE_NODE: Prints the transaction to the printer`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Reads the Transaction Master database`
- **FP** — `DELETE_NODE: Saves the Transaction`
- **FP** — `DELETE_NODE: Wants to make a general patient payment`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Adds it to the list`
- **FP** — `DELETE_NODE: Displays a general patient payment form`
- **FP** — `DELETE_NODE: Reads the Patient and Registration Database`
- **FP** — `DELETE_NODE: Enters the transaction code, transaction type, quantity`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Displays the price`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Adds it to the list`
- **FP** — `INSERT_NODE: Displays a general patient payment form`
- **FP** — `INSERT_NODE: Saves the Transaction`
- **FP** — `INSERT_NODE: Selects a save button`
- **FP** — `INSERT_NODE: Displays the query results`
- **FP** — `INSERT_NODE: Selects an add button`
- **FP** — `INSERT_NODE: Displays it to the table`
- **FP** — `INSERT_NODE: Prints the transaction to the printer`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Saves the Transaction`
- **FP** — `INSERT_NODE: Chooses the type of payment`
- **FP** — `INSERT_NODE: Displays the price`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Enters the transaction code, transaction type, quantity`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: Reads the Patient and Registration Database`
- **FP** — `INSERT_NODE: Wants to make a general patient payment`
- **FP** — `INSERT_NODE: Reads the Transaction Master database`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Enter the medical record ID`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Enters the transaction code, transaction type, quantity`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Transaction`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Transaction`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Selects a save button`
- **FP** — `INSERT_FLOW: <start event> -> Wants to make a general patient payment`
- **FP** — `INSERT_FLOW: Adds it to the list -> Displays it to the table`
- **FP** — `INSERT_FLOW: Chooses the type of payment -> Reads the Transaction Master database`
- **FP** — `INSERT_FLOW: Displays a general patient payment form -> Enter the medical record ID`
- **FP** — `INSERT_FLOW: Displays it to the table -> Selects an add button`
- **FP** — `INSERT_FLOW: Displays the price -> Adds it to the list`
- **FP** — `INSERT_FLOW: Displays the query results -> Chooses the type of payment`
- **FP** — `INSERT_FLOW: Enter the medical record ID -> Reads the Patient and Registration Database`
- **FP** — `INSERT_FLOW: Enters the transaction code, transaction type, quantity -> Displays the price`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Prints the transaction to the printer -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Reads the Patient and Registration Database -> Displays the query results`
- **FP** — `INSERT_FLOW: Reads the Transaction Master database -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the Transaction -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the Transaction -> Prints the transaction to the printer`
- **FP** — `INSERT_FLOW: Selects a save button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects an add button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Wants to make a general patient payment -> Displays a general patient payment form`

## Operations — name

### Ground truth
- **TP** — `MARKER_CHANGE: Enter the medical record ID`

### Detected
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
- **FP** — `DELETE_FLOW: Saves the Transaction -> Prints the transaction to the printer`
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
- **FP** — `INSERT_FLOW: Saves the Transaction -> Prints the transaction to the printer`
- **FP** — `INSERT_FLOW: Selects a save button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects an add button -> <exclusive gateway (XOR)>`

## Operations — structure

### Ground truth
- **TP** — `MARKER_CHANGE: Enter the medical record ID`

### Detected
- **TP** — `MARKER_CHANGE: Enter the medical record ID`

## Operations — hybrid

### Ground truth
- **TP** — `MARKER_CHANGE: Enter the medical record ID`

### Detected
- **TP** — `MARKER_CHANGE: Enter the medical record ID`
