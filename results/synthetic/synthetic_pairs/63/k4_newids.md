# Synthetic test: reference vs k4_newids

- Base dataset: `63`
- Mutations: **k=4** · ID policy: **newids**
- Injected changes: node_type_change, rename_node, gateway_type_change, insert_node
- Reference: `63/reference.bpmn`
- Variant: `63/k4_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 3 | 38 | 4 | 0.073 | 0.429 | 0.125 | 41 | 7 | False | behavioral_change |
| name | 6 | 15 | 1 | 0.286 | 0.857 | 0.429 | 21 | 7 | False | behavioral_change |
| structure | 3 | 38 | 4 | 0.073 | 0.429 | 0.125 | 41 | 7 | False | behavioral_change |
| hybrid | 7 | 0 | 0 | 1.000 | 1.000 | 1.000 | 7 | 7 | False | behavioral_change |

## Operations — id

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 4`
- **FN** — `NODE_TYPE_CHANGE: Queries database`
- **FN** — `RENAME_NODE: Enters the financial record ID number`
- **FN** — `DELETE_FLOW: Queries database -> Displays the query result`
- **FN** — `GATEWAY_TYPE_CHANGE: <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`

### Detected
- **FP** — `DELETE_NODE: Queries database`
- **FP** — `DELETE_NODE: Enters the medical record ID number`
- **FP** — `DELETE_NODE: Saves the Patient information`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Wants to Update Patient Information`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Displays the query result`
- **FP** — `DELETE_NODE: Displays form of Updates Patient Information`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Enter an update information`
- **FP** — `DELETE_NODE: Select an update button`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Saves the Patient information`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: Displays form of Updates Patient Information`
- **FP** — `INSERT_NODE: Select an update button`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Wants to Update Patient Information`
- **FP** — `INSERT_NODE: Queries database`
- **FP** — `INSERT_NODE: Displays the query result`
- **TP** — `INSERT_NODE: Adds verification step 4`
- **FP** — `INSERT_NODE: Enters the financial record ID number`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <parallel gateway (AND)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Enter an update information`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Patient information`
- **FP** — `INSERT_FLOW: <parallel gateway (AND)> -> <end event>`
- **FP** — `INSERT_FLOW: <start event> -> Wants to Update Patient Information`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **FP** — `INSERT_FLOW: Displays form of Updates Patient Information -> Enters the financial record ID number`
- **FP** — `INSERT_FLOW: Displays the query result -> Enter an update information`
- **FP** — `INSERT_FLOW: Enter an update information -> Select an update button`
- **FP** — `INSERT_FLOW: Enters the financial record ID number -> Queries database`
- **FP** — `INSERT_FLOW: Invisible Task -> <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`
- **FP** — `INSERT_FLOW: Saves the Patient information -> <parallel gateway (AND)>`
- **FP** — `INSERT_FLOW: Select an update button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Wants to Update Patient Information -> Displays form of Updates Patient Information`

## Operations — name

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 4`
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`
- **TP** — `DELETE_FLOW: Queries database -> Displays the query result`
- **FN** — `GATEWAY_TYPE_CHANGE: <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`

### Detected
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <end event>`
- **TP** — `INSERT_NODE: Adds verification step 4`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <parallel gateway (AND)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`
- **TP** — `DELETE_FLOW: Queries database -> Displays the query result`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Patient information`
- **FP** — `INSERT_FLOW: <parallel gateway (AND)> -> <end event>`
- **FP** — `INSERT_FLOW: <start event> -> Wants to Update Patient Information`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **FP** — `INSERT_FLOW: Invisible Task -> <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`
- **FP** — `INSERT_FLOW: Saves the Patient information -> <parallel gateway (AND)>`
- **FP** — `INSERT_FLOW: Select an update button -> <exclusive gateway (XOR)>`

## Operations — structure

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 4`
- **FN** — `NODE_TYPE_CHANGE: Queries database`
- **FN** — `RENAME_NODE: Enters the financial record ID number`
- **FN** — `DELETE_FLOW: Queries database -> Displays the query result`
- **FN** — `GATEWAY_TYPE_CHANGE: <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`

### Detected
- **FP** — `DELETE_NODE: Queries database`
- **FP** — `DELETE_NODE: Enters the medical record ID number`
- **FP** — `DELETE_NODE: Saves the Patient information`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Wants to Update Patient Information`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Displays the query result`
- **FP** — `DELETE_NODE: Displays form of Updates Patient Information`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Enter an update information`
- **FP** — `DELETE_NODE: Select an update button`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Saves the Patient information`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: Displays form of Updates Patient Information`
- **FP** — `INSERT_NODE: Select an update button`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Wants to Update Patient Information`
- **FP** — `INSERT_NODE: Queries database`
- **FP** — `INSERT_NODE: Displays the query result`
- **TP** — `INSERT_NODE: Adds verification step 4`
- **FP** — `INSERT_NODE: Enters the financial record ID number`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: <parallel gateway (AND)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Enter an update information`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the Patient information`
- **FP** — `INSERT_FLOW: <parallel gateway (AND)> -> <end event>`
- **FP** — `INSERT_FLOW: <start event> -> Wants to Update Patient Information`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **FP** — `INSERT_FLOW: Displays form of Updates Patient Information -> Enters the financial record ID number`
- **FP** — `INSERT_FLOW: Displays the query result -> Enter an update information`
- **FP** — `INSERT_FLOW: Enter an update information -> Select an update button`
- **FP** — `INSERT_FLOW: Enters the financial record ID number -> Queries database`
- **FP** — `INSERT_FLOW: Invisible Task -> <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`
- **FP** — `INSERT_FLOW: Saves the Patient information -> <parallel gateway (AND)>`
- **FP** — `INSERT_FLOW: Select an update button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Wants to Update Patient Information -> Displays form of Updates Patient Information`

## Operations — hybrid

### Ground truth
- **TP** — `INSERT_NODE: Adds verification step 4`
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`
- **TP** — `DELETE_FLOW: Queries database -> Displays the query result`
- **TP** — `GATEWAY_TYPE_CHANGE: <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`

### Detected
- **TP** — `INSERT_NODE: Adds verification step 4`
- **TP** — `NODE_TYPE_CHANGE: Queries database`
- **TP** — `RENAME_NODE: Enters the financial record ID number`
- **TP** — `DELETE_FLOW: Queries database -> Displays the query result`
- **TP** — `GATEWAY_TYPE_CHANGE: <parallel gateway (AND)>`
- **TP** — `INSERT_FLOW: Adds verification step 4 -> Displays the query result`
- **TP** — `INSERT_FLOW: Queries database -> Adds verification step 4`
