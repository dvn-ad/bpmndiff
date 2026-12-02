# Synthetic test: reference vs k4_newids

- Base dataset: `56`
- Mutations: **k=4** · ID policy: **newids**
- Injected changes: rename_node, insert_node, node_type_change, rename_lane
- Reference: `56/reference.bpmn`
- Variant: `56/k4_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 3 | 34 | 4 | 0.081 | 0.429 | 0.136 | 37 | 7 | False | behavioral_change |
| name | 6 | 14 | 1 | 0.300 | 0.857 | 0.444 | 20 | 7 | False | behavioral_change |
| structure | 3 | 34 | 4 | 0.081 | 0.429 | 0.136 | 37 | 7 | False | behavioral_change |
| hybrid | 7 | 0 | 0 | 1.000 | 1.000 | 1.000 | 7 | 7 | False | behavioral_change |

## Operations — id

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 1`
- **FN** — `NODE_TYPE_CHANGE: Queries the Patient database,`
- **FN** — `RENAME_NODE: Enters the supplier's name`
- **FN** — `RENAME_LANE: Front Office`
- **FN** — `DELETE_FLOW: Displays the query results to a table -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`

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
- **FP** — `INSERT_NODE: Wants Search for patient data information`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: Selects a search button`
- **FP** — `INSERT_NODE: Displays the Search for patient data information form`
- **FP** — `INSERT_NODE: Displays the query results to a table`
- **TP** — `INSERT_NODE: Adds verification step 1`
- **FP** — `INSERT_NODE: Queries the Patient database,`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Enters the supplier's name`
- **FP** — `DELETE_LANE: FO`
- **FP** — `INSERT_LANE: Front Office`
- **FP** — `INSERT_FLOW: Enters the supplier's name -> Selects a search button`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Queries the Patient database,`
- **FP** — `INSERT_FLOW: <start event> -> Wants Search for patient data information`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays the Search for patient data information form -> Enters the supplier's name`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Queries the Patient database, -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: Selects a search button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Wants Search for patient data information -> Displays the Search for patient data information form`

## Operations — name

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 1`
- **TP** — `NODE_TYPE_CHANGE: Queries the Patient database,`
- **TP** — `RENAME_NODE: Enters the supplier's name`
- **TP** — `RENAME_LANE: Front Office`
- **FN** — `DELETE_FLOW: Displays the query results to a table -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`

### Detected
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **TP** — `INSERT_NODE: Adds verification step 1`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **TP** — `NODE_TYPE_CHANGE: Queries the Patient database,`
- **TP** — `RENAME_NODE: Enters the supplier's name`
- **TP** — `RENAME_LANE: Front Office`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Queries the Patient database,`
- **FP** — `INSERT_FLOW: <start event> -> Wants Search for patient data information`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects a search button -> <exclusive gateway (XOR)>`

## Operations — structure

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 1`
- **FN** — `NODE_TYPE_CHANGE: Queries the Patient database,`
- **FN** — `RENAME_NODE: Enters the supplier's name`
- **FN** — `RENAME_LANE: Front Office`
- **FN** — `DELETE_FLOW: Displays the query results to a table -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`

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
- **FP** — `INSERT_NODE: Wants Search for patient data information`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: Selects a search button`
- **FP** — `INSERT_NODE: Displays the Search for patient data information form`
- **FP** — `INSERT_NODE: Displays the query results to a table`
- **TP** — `INSERT_NODE: Adds verification step 1`
- **FP** — `INSERT_NODE: Queries the Patient database,`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Enters the supplier's name`
- **FP** — `DELETE_LANE: FO`
- **FP** — `INSERT_LANE: Front Office`
- **FP** — `INSERT_FLOW: Enters the supplier's name -> Selects a search button`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Queries the Patient database,`
- **FP** — `INSERT_FLOW: <start event> -> Wants Search for patient data information`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays the Search for patient data information form -> Enters the supplier's name`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Queries the Patient database, -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: Selects a search button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Wants Search for patient data information -> Displays the Search for patient data information form`

## Operations — hybrid

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 1`
- **TP** — `NODE_TYPE_CHANGE: Queries the Patient database,`
- **TP** — `RENAME_NODE: Enters the supplier's name`
- **TP** — `RENAME_LANE: Front Office`
- **TP** — `DELETE_FLOW: Displays the query results to a table -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`

### Detected
- **TP** — `INSERT_NODE: Adds verification step 1`
- **TP** — `NODE_TYPE_CHANGE: Queries the Patient database,`
- **TP** — `RENAME_NODE: Enters the supplier's name`
- **TP** — `RENAME_LANE: Front Office`
- **TP** — `DELETE_FLOW: Displays the query results to a table -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Adds verification step 1 -> <exclusive gateway (XOR)>`
- **TP** — `INSERT_FLOW: Displays the query results to a table -> Adds verification step 1`
