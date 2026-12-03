# Day 1 – Introduction to Large Language Models

## Objective
Connect a Python notebook to a hosted Large Language Model (LLM), provide business-specific instructions and generate a response to a customer question.

## Concepts

### 1. Large Language Model (LLM)
A Large Language Model is an AI model trained on large amounts of text. It can understand and generate language, answer questions, summarize information and assist with other text-based tasks.

### 2. LLM API
An API lets a Python application send a request to a hosted model and receive its response. The model runs on the provider's infrastructure rather than inside the notebook.

### 3. System prompt
A system prompt sets the assistant's role, facts, rules and response style. In this exercise, the assistant represents Sweet Crumbs Home Bakery.

### 4. User prompt
A user prompt is the question or instruction submitted by the customer.

### 5. Temperature
Temperature controls variation in generated responses. A lower value is generally useful when consistent, factual answers are preferred.

### 6. Prompt injection and Prompt Guard
Prompt injection is an attempt to make a model ignore its intended instructions. The notebook separately tests a Prompt Guard model. This is an experiment, not a complete security solution.

## Practical work
- Install and import the LangChain Groq integration.
- Load the Groq API key from Google Colab Secrets.
- Initialize a chat model.
- Create the bakery system prompt.
- Write an `ask()` function.
- Test the assistant with a customer question.
- Run a separate Prompt Guard example.

## Expected learning outcome
Understand the basic LLM request/response cycle and how system instructions influence an assistant's responses.


