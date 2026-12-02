# Synthetic test: reference vs k1_newids

- Base dataset: `65`
- Mutations: **k=1** · ID policy: **newids**
- Injected changes: flow_condition_change
- Reference: `65/reference.bpmn`
- Variant: `65/k1_newids.bpmn`

Ground truth is taken from the synthetic generator. Operations are matched by change type and canonical element/flow identity.

## Comparison by alignment mode

| Mode | TP | FP | FN | Precision | Recall | F1 | Predicted | Expected | Behaviour equivalent | Fusion verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| id | 0 | 70 | 1 | 0.000 | 0.000 | 0.000 | 70 | 1 | True | structural_change_non_behavioral |
| name | 0 | 39 | 1 | 0.000 | 0.000 | 0.000 | 39 | 1 | True | structural_change_non_behavioral |
| structure | 0 | 32 | 1 | 0.000 | 0.000 | 0.000 | 32 | 1 | True | structural_change_non_behavioral |
| hybrid | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 | 1 | 1 | True | unchanged |

## Operations — id

### Ground truth
- **FN** — `FLOW_CONDITION_CHANGE: <exclusive gateway (XOR)> -> Displays the message "data not found".`

### Detected
- **FP** — `DELETE_NODE: Deceased`
- **FP** — `DELETE_NODE: Sreads the Registration database`
- **FP** — `DELETE_NODE: Enters register number of a patient`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Bad not emerfency`
- **FP** — `DELETE_NODE: Bad`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Selects the condition button`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Wants to create an Emergency room Triage`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: Selects the save button`
- **FP** — `DELETE_NODE: Displays patient information`
- **FP** — `DELETE_NODE: Displays the Emergency room Triage form`
- **FP** — `DELETE_NODE: Saves the triages`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: Displays the message "data not found".`
- **FP** — `DELETE_NODE: Emerfency`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Selects the condition button`
- **FP** — `INSERT_NODE: Sreads the Registration database`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Displays the message "data not found".`
- **FP** — `INSERT_NODE: Wants to create an Emergency room Triage`
- **FP** — `INSERT_NODE: Bad`
- **FP** — `INSERT_NODE: Displays patient information`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: Enters register number of a patient`
- **FP** — `INSERT_NODE: Bad not emerfency`
- **FP** — `INSERT_NODE: Displays the Emergency room Triage form`
- **FP** — `INSERT_NODE: Deceased`
- **FP** — `INSERT_NODE: Emerfency`
- **FP** — `INSERT_NODE: Selects the save button`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_NODE: Saves the triages`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Bad not emerfency`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Bad`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Deceased`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Displays patient information`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Displays the message "data not found".`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Emerfency`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the triages`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Selects the condition button`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Selects the save button`
- **FP** — `INSERT_FLOW: <start event> -> Wants to create an Emergency room Triage`
- **FP** — `INSERT_FLOW: Bad not emerfency -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Bad -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Deceased -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays patient information -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays the Emergency room Triage form -> Enters register number of a patient`
- **FP** — `INSERT_FLOW: Displays the message "data not found". -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Emerfency -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Enters register number of a patient -> Sreads the Registration database`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the triages -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects the condition button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects the save button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Sreads the Registration database -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Wants to create an Emergency room Triage -> Displays the Emergency room Triage form`

## Operations — name

### Ground truth
- **FN** — `FLOW_CONDITION_CHANGE: <exclusive gateway (XOR)> -> Displays the message "data not found".`

### Detected
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `DELETE_NODE: <start event>`
- **FP** — `DELETE_NODE: <end event>`
- **FP** — `DELETE_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <end event>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <exclusive gateway (XOR)>`
- **FP** — `INSERT_NODE: <start event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> <end event>`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Bad not emerfency`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Bad`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Deceased`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Displays patient information`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Displays the message "data not found".`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Emerfency`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the triages`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Selects the condition button`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Selects the save button`
- **FP** — `INSERT_FLOW: <start event> -> Wants to create an Emergency room Triage`
- **FP** — `INSERT_FLOW: Bad not emerfency -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Bad -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Deceased -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays patient information -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays the message "data not found". -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Emerfency -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the triages -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects the condition button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Selects the save button -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Sreads the Registration database -> <exclusive gateway (XOR)>`

## Operations — structure

### Ground truth
- **FN** — `FLOW_CONDITION_CHANGE: <exclusive gateway (XOR)> -> Displays the message "data not found".`

### Detected
- **FP** — `DELETE_NODE: Deceased`
- **FP** — `DELETE_NODE: Bad not emerfency`
- **FP** — `DELETE_NODE: Bad`
- **FP** — `DELETE_NODE: Invisible Task`
- **FP** — `DELETE_NODE: Displays patient information`
- **FP** — `DELETE_NODE: Saves the triages`
- **FP** — `DELETE_NODE: Displays the message "data not found".`
- **FP** — `DELETE_NODE: Emerfency`
- **FP** — `INSERT_NODE: Invisible Task`
- **FP** — `INSERT_NODE: Displays the message "data not found".`
- **FP** — `INSERT_NODE: Bad`
- **FP** — `INSERT_NODE: Displays patient information`
- **FP** — `INSERT_NODE: Bad not emerfency`
- **FP** — `INSERT_NODE: Deceased`
- **FP** — `INSERT_NODE: Emerfency`
- **FP** — `INSERT_NODE: Saves the triages`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Bad not emerfency`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Bad`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Deceased`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Displays patient information`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Displays the message "data not found".`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Emerfency`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Invisible Task`
- **FP** — `INSERT_FLOW: <exclusive gateway (XOR)> -> Saves the triages`
- **FP** — `INSERT_FLOW: Bad not emerfency -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Bad -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Deceased -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays patient information -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Displays the message "data not found". -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Emerfency -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Invisible Task -> <exclusive gateway (XOR)>`
- **FP** — `INSERT_FLOW: Saves the triages -> <exclusive gateway (XOR)>`

## Operations — hybrid

### Ground truth
- **TP** — `FLOW_CONDITION_CHANGE: <exclusive gateway (XOR)> -> Displays the message "data not found".`

### Detected
- **TP** — `FLOW_CONDITION_CHANGE: <exclusive gateway (XOR)> -> Displays the message "data not found".`
