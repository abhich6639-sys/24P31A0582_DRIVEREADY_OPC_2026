# Day 2 – LLM API Integration with Python

## Objective
Call an LLM directly from Python using an OpenAI-compatible SDK and add basic application logic around the model.

## Concepts

### 1. OpenAI-compatible API
The notebook uses the OpenAI Python SDK with Groq's compatible API endpoint. The SDK sends requests to Groq because the `base_url` is configured for Groq.

### 2. Python dictionaries
A dictionary stores information as key-value pairs. The menu uses product names as keys and prices as values. An order is also represented as a dictionary.

### 3. Safe dictionary lookup
Dictionary indexing raises an error if a key is missing. The `.get()` method can return a fallback value when an item is not present.

### 4. JSON serialization
`json.dumps()` converts a Python object into JSON text. `json.loads()` converts JSON text back into a Python object.

### 5. Functions
A reusable function such as `get_price()` keeps business logic separate from the chatbot conversation code.

### 6. Conversation history
The application stores earlier messages and sends recent messages with the next user request. This gives the model conversational context.

### 7. Error handling
API calls may fail because of rate limits or connection problems. The notebook catches these errors and returns a friendly fallback response.

### 8. Logging decorator
The `log_call` decorator prints a function call and its returned value, helping observe when a function is executed.

## Practical work
- Install the OpenAI SDK.
- Connect to Groq using its OpenAI-compatible endpoint.
- Create the bakery menu and order dictionaries.
- Calculate order totals.
- Convert order data to and from JSON.
- Write a reusable price function.
- Build a terminal-style chatbot loop with conversation history.
- Handle rate-limit and connection errors.

## Expected learning outcome
Understand how to connect an LLM to Python without LangChain and how to combine model calls with ordinary Python business logic.

## Important
The notebook includes two versions of `get_price()` as a learning progression. The chatbot loop runs continuously until the user enters `bye`, `exit` or `quit`.
