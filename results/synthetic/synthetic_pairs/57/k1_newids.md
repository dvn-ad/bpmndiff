# Synthetic test: reference vs k1_newids

- Base dataset: `57`
- Mutations: **k=1** · ID policy: **newids**
- Injected changes: insert_node
- Reference: `57/reference.bpmn`
- Variant: `57/k1_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 3 | 22 | 1 | 0.120 | 0.750 | 0.207 | 25 | 4 | False | behavioral_change |
| name | 4 | 6 | 0 | 0.400 | 1.000 | 0.571 | 10 | 4 | False | behavioral_change |
| structure | 3 | 22 | 1 | 0.120 | 0.750 | 0.207 | 25 | 4 | False | behavioral_change |
| hybrid | 4 | 0 | 0 | 1.000 | 1.000 | 1.000 | 4 | 4 | False | behavioral_change |

## Operations — id

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FN** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **FP** — `DELETE_NODE: Selects the room category`
- **FP** — `DELETE_NODE: Queries to the Rooms database`
- **FP** — `DELETE_NODE: Displays the query results to a table`
- **FP** — `DELETE_NODE: Wants Looking for room data`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Displays the Looking for room data form`
- **FP** — `DELETE_NODE: Reads the Room database`
- **FP** — `INSERT_NODE: Selects the room category`
- **FP** — `INSERT_NODE: Displays the Looking for room data form`
- **FP** — `INSERT_NODE: Wants Looking for room data`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <start event>`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FP** — `INSERT_NODE: Displays the query results to a table`
- **FP** — `INSERT_NODE: Queries to the Rooms database`
- **FP** — `INSERT_NODE: Reads the Room database`
- **FP** — `INSERT_FLOW: <start event> -> Wants Looking for room data`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: Displays the Looking for room data form -> Selects the room category`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <end event>`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **FP** — `INSERT_FLOW: Reads the Room database -> Displays the Looking for room data form`
- **FP** — `INSERT_FLOW: Selects the room category -> Queries to the Rooms database`
- **FP** — `INSERT_FLOW: Wants Looking for room data -> Reads the Room database`

## Operations — name

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <start event>`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: <start event> -> Wants Looking for room data`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <end event>`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

## Operations — structure

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FN** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **FP** — `DELETE_NODE: Selects the room category`
- **FP** — `DELETE_NODE: Queries to the Rooms database`
- **FP** — `DELETE_NODE: Displays the query results to a table`
- **FP** — `DELETE_NODE: Wants Looking for room data`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Displays the Looking for room data form`
- **FP** — `DELETE_NODE: Reads the Room database`
- **FP** — `INSERT_NODE: Selects the room category`
- **FP** — `INSERT_NODE: Displays the Looking for room data form`
- **FP** — `INSERT_NODE: Wants Looking for room data`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <start event>`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FP** — `INSERT_NODE: Displays the query results to a table`
- **FP** — `INSERT_NODE: Queries to the Rooms database`
- **FP** — `INSERT_NODE: Reads the Room database`
- **FP** — `INSERT_FLOW: <start event> -> Wants Looking for room data`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: Displays the Looking for room data form -> Selects the room category`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <end event>`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **FP** — `INSERT_FLOW: Reads the Room database -> Displays the Looking for room data form`
- **FP** — `INSERT_FLOW: Selects the room category -> Queries to the Rooms database`
- **FP** — `INSERT_FLOW: Wants Looking for room data -> Reads the Room database`

## Operations — hybrid

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
