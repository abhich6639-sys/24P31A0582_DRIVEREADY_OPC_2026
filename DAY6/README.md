# Day 6 – LangGraph and Intent-Based Routing

## Objective
Organize the bakery assistant as a graph workflow and send different customer requests to specialized handlers based on detected intent.

## Concepts

### 1. LangGraph
LangGraph is a framework for building stateful workflows and agents. A graph consists of nodes that perform work and edges that connect the steps.

### 2. State
State is the shared data passed through the workflow. The notebook defines `BakeryState` with the customer message, detected intent and final reply.

### 3. Node
A node is a function that performs one step, such as classifying intent or generating an answer.

### 4. Edge
An edge connects nodes and defines which step runs next.

### 5. START and END
`START` identifies the graph entry point and `END` identifies completion.

### 6. Conditional routing
A conditional edge selects the next node based on the state. Here, the intent classifier selects `order`, `faq` or `other`.

### 7. Structured output
Pydantic defines the permitted intent values. The model returns a structured intent result rather than an unrestricted text label.

## Intent categories

| Intent | Meaning | Destination |
|---|---|---|
| `order` | Customer wants to buy or book a product | Order agent |
| `faq` | Customer asks about prices, timings or policies | FAQ agent |
| `other` | Greeting or unrelated request | Other handler |

## Workflow
1. Receive a customer message.
2. Classify the intent.
3. Store the detected intent in graph state.
4. Route to the matching handler.
5. Generate a response.
6. Return the final reply.

## Practical work
- Define `BakeryState`.
- Define the Pydantic `Intent` schema.
- Create a structured-output classifier.
- Create FAQ and Order agents.
- Define graph nodes.
- Add a conditional routing function.
- Connect the graph to START and END.
- Compile, visualize and stream the graph.
- Test order, FAQ and greeting messages.

## Expected learning outcome
Understand how to create a stateful workflow with LangGraph and how conditional routing can send requests to different specialized agents.

## Important
The notebook contains an earlier simple graph demonstration with a placeholder FAQ response. The later graph implementation is the more complete example because it defines FAQ, Order and Other handlers. The Day 6 code also uses tools defined in earlier notebook days, so run the required Day 4 and Day 5 setup cells first or recreate those tools in the same application.
