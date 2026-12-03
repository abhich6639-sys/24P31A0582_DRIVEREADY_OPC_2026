# Day 3 – Building a Chatbot with LangChain

## Objective
Build a reusable LLM chatbot using LangChain prompt templates, conversation history and an output parser.

## Concepts

### 1. LangChain
LangChain is a framework for developing applications powered by language models. It provides components for prompts, models, output parsers, tools and retrieval workflows.

### 2. ChatPromptTemplate
A chat prompt template defines the messages sent to the model. It can combine fixed system instructions with dynamic input variables.

### 3. MessagesPlaceholder
`MessagesPlaceholder` inserts a list of previous conversation messages into the prompt.

### 4. StrOutputParser
`StrOutputParser` converts the model response into a plain string.

### 5. LCEL
LangChain Expression Language (LCEL) allows components to be connected using the pipe operator. In this notebook, the prompt, LLM and output parser are composed into a chain.

### 6. Chain
A chain connects components in a defined sequence. The example is: prompt template → LLM → string output parser.

### 7. Testing
The notebook defines a CSV-based test runner. It reads a question and an expected phrase, calls the chain and checks whether the expected phrase appears in the answer.

## Practical work
- Install LangChain and the Groq integration.
- Initialize the model.
- Create a system prompt.
- Add chat history using `MessagesPlaceholder`.
- Connect the prompt, LLM and parser.
- Create an `ask()` function.
- Run simple response tests from a CSV file.

## Expected learning outcome
Understand how LangChain components simplify the structure of an LLM application and how conversation history can be included in a prompt.

## Important
The notebook calls `/content/test.csv`. Create that file with columns named `question` and `must_include` before running `run_tests()`. The test checks phrase inclusion only; it is not a complete measure of answer quality.
