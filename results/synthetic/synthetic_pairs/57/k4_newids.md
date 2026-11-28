# Synthetic test: reference vs k4_newids

- Base dataset: `57`
- Mutations: **k=4** · ID policy: **newids**
- Injected changes: insert_node, delete_node, flow_condition_change, data_change
- Reference: `57/reference.bpmn`
- Variant: `57/k4_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 6 | 18 | 2 | 0.250 | 0.750 | 0.375 | 24 | 8 | False | behavioral_change |
| name | 8 | 6 | 0 | 0.571 | 1.000 | 0.727 | 14 | 8 | False | behavioral_change |
| structure | 2 | 3 | 6 | 0.400 | 0.250 | 0.308 | 5 | 8 | True | semantic_change |
| hybrid | 8 | 0 | 0 | 1.000 | 1.000 | 1.000 | 8 | 8 | False | behavioral_change |

## Operations — id

### Ground truth
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FN** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **FN** — `FLOW_CONDITION_CHANGE: Wants Looking for room data -> Reads the Room database`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **TP** — `DATA_CHANGE: Audit log 2`

### Detected
- **TP** — `DELETE_NODE: Selects the room category`
- **FP** — `DELETE_NODE: Queries to the Rooms database`
- **FP** — `DELETE_NODE: Displays the query results to a table`
- **FP** — `DELETE_NODE: Wants Looking for room data`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Displays the Looking for room data form`
- **FP** — `DELETE_NODE: Reads the Room database`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FP** — `INSERT_NODE: Displays the Looking for room data form`
- **FP** — `INSERT_NODE: Wants Looking for room data`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: Queries to the Rooms database`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: Displays the query results to a table`
- **FP** — `INSERT_NODE: Reads the Room database`
- **FP** — `INSERT_FLOW: <start event> -> Wants Looking for room data`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <end event>`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **FP** — `INSERT_FLOW: Reads the Room database -> Displays the Looking for room data form`
- **FP** — `INSERT_FLOW: Wants Looking for room data -> Reads the Room database`
- **TP** — `DATA_CHANGE: Audit log 2`

## Operations — name

### Ground truth
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `FLOW_CONDITION_CHANGE: Wants Looking for room data -> Reads the Room database`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **TP** — `DATA_CHANGE: Audit log 2`

### Detected
- **TP** — `DELETE_NODE: Selects the room category`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `FLOW_CONDITION_CHANGE: Wants Looking for room data -> Reads the Room database`
- **FP** — `INSERT_FLOW: <start event> -> Wants Looking for room data`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <end event>`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **TP** — `DATA_CHANGE: Audit log 2`

## Operations — structure

### Ground truth
- **FN** — `DELETE_NODE: Selects the room category`
- **FN** — `INSERT_NODE: Adds verification step 2`
- **FN** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `FLOW_CONDITION_CHANGE: Wants Looking for room data -> Reads the Room database`
- **FN** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **FN** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **FN** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **TP** — `DATA_CHANGE: Audit log 2`

### Detected
- **FP** — `RENAME_NODE: Queries to the Rooms database`
- **FP** — `RENAME_NODE: Adds verification step 2`
- **FP** — `MOVE_LANE: Queries to the Rooms database`
- **TP** — `FLOW_CONDITION_CHANGE: Wants Looking for room data -> Reads the Room database`
- **TP** — `DATA_CHANGE: Audit log 2`

## Operations — hybrid

### Ground truth
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `FLOW_CONDITION_CHANGE: Wants Looking for room data -> Reads the Room database`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **TP** — `DATA_CHANGE: Audit log 2`

### Detected
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `FLOW_CONDITION_CHANGE: Wants Looking for room data -> Reads the Room database`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **TP** — `DATA_CHANGE: Audit log 2`
