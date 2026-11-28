# Synthetic test: reference vs k2_newids

- Base dataset: `57`
- Mutations: **k=2** · ID policy: **newids**
- Injected changes: insert_node, delete_node
- Reference: `57/reference.bpmn`
- Variant: `57/k2_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 5 | 18 | 1 | 0.217 | 0.833 | 0.345 | 23 | 6 | False | behavioral_change |
| name | 6 | 6 | 0 | 0.500 | 1.000 | 0.667 | 12 | 6 | False | behavioral_change |
| structure | 0 | 3 | 6 | 0.000 | 0.000 | 0.000 | 3 | 6 | True | semantic_change |
| hybrid | 6 | 0 | 0 | 1.000 | 1.000 | 1.000 | 6 | 6 | False | behavioral_change |

## Operations — id

### Ground truth
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FN** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **TP** — `DELETE_NODE: Selects the room category`
- **FP** — `DELETE_NODE: Queries to the Rooms database`
- **FP** — `DELETE_NODE: Displays the query results to a table`
- **FP** — `DELETE_NODE: Wants Looking for room data`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Displays the Looking for room data form`
- **FP** — `DELETE_NODE: Reads the Room database`
- **FP** — `INSERT_NODE: Queries to the Rooms database`
- **FP** — `INSERT_NODE: Displays the Looking for room data form`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: Reads the Room database`
- **FP** — `INSERT_NODE: Wants Looking for room data`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **FP** — `INSERT_NODE: Displays the query results to a table`
- **FP** — `INSERT_FLOW: <start event> -> Wants Looking for room data`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <end event>`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
- **FP** — `INSERT_FLOW: Reads the Room database -> Displays the Looking for room data form`
- **FP** — `INSERT_FLOW: Wants Looking for room data -> Reads the Room database`

## Operations — name

### Ground truth
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **TP** — `DELETE_NODE: Selects the room category`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <end event>`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **FP** — `INSERT_FLOW: <start event> -> Wants Looking for room data`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **FP** — `INSERT_FLOW: Displays the query results to a table -> <end event>`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

## Operations — structure

### Ground truth
- **FN** — `DELETE_NODE: Selects the room category`
- **FN** — `INSERT_NODE: Adds verification step 2`
- **FN** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **FN** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **FN** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **FN** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **FP** — `RENAME_NODE: Queries to the Rooms database`
- **FP** — `RENAME_NODE: Adds verification step 2`
- **FP** — `MOVE_LANE: Queries to the Rooms database`

## Operations — hybrid

### Ground truth
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`

### Detected
- **TP** — `DELETE_NODE: Selects the room category`
- **TP** — `INSERT_NODE: Adds verification step 2`
- **TP** — `DELETE_FLOW: Queries to the Rooms database -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Adds verification step 2 -> Displays the query results to a table`
- **TP** — `INSERT_FLOW: Displays the Looking for room data form -> Queries to the Rooms database`
- **TP** — `INSERT_FLOW: Queries to the Rooms database -> Adds verification step 2`
