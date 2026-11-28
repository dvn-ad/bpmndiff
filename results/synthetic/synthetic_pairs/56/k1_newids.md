# Synthetic test: reference vs k1_newids

- Base dataset: `56`
- Mutations: **k=1** · ID policy: **newids**
- Injected changes: rename_node
- Reference: `56/reference.bpmn`
- Variant: `56/k1_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 0 | 33 | 1 | 0.000 | 0.000 | 0.000 | 33 | 1 | False | behavioral_change |
| name | 1 | 15 | 0 | 0.062 | 1.000 | 0.118 | 16 | 1 | True | structural_change_non_behavioral |
| structure | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 | 1 | 1 | True | non_behavioral_rename |
| hybrid | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 | 1 | 1 | True | non_behavioral_rename |

## Operations — id

### Ground truth
- **FN** — `RENAME_NODE: Enters the supplier's name`

### Detected
- **FP** — `DELETE_NODE: Enters the patient's name`
- **FP** — `DELETE_NODE: Queries the Patient database,`
- **FP** — `DELETE_NODE: Displays the query results to a table`
- **FP** — `DELETE_NODE: Wants Search for patient data information`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Selects a search button`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Displays the Search for patient data information form`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Selects a search button`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: Queries the Patient database,`
- **FP** — `INSERT_NODE: Displays the Search for patient data information form`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Enters the supplier's name`
- **FP** — `INSERT_NODE: Displays the query results to a table`
- **FP** — `INSERT_NODE: Wants Search for patient data information`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Enters the supplier's name -> Selects a search button`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Queries the Patient database,`
- **FP** — `INSERT_FLOW: <start event> -> Wants Search for patient data information`
- **FP** — `INSERT_FLOW: Displays the Search for patient data information form -> Enters the supplier's name`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Queries the Patient database, -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: Selects a search button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Wants Search for patient data information -> Displays the Search for patient data information form`

## Operations — name

### Ground truth
- **TP** — `RENAME_NODE: Enters the supplier's name`

### Detected
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **TP** — `RENAME_NODE: Enters the supplier's name`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Queries the Patient database,`
- **FP** — `INSERT_FLOW: <start event> -> Wants Search for patient data information`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects a search button -> <exclusive gateway (XOR)>`

## Operations — structure

### Ground truth
- **TP** — `RENAME_NODE: Enters the supplier's name`

### Detected
- **TP** — `RENAME_NODE: Enters the supplier's name`

## Operations — hybrid

### Ground truth
- **TP** — `RENAME_NODE: Enters the supplier's name`

### Detected
- **TP** — `RENAME_NODE: Enters the supplier's name`
