# Day 5 – Retrieval-Augmented Generation (RAG) and ChromaDB

## Objective
Allow the bakery assistant to retrieve relevant policy information from a FAQ knowledge base and use it when answering customers.

## Concepts

### 1. Retrieval-Augmented Generation (RAG)
RAG combines information retrieval with language generation. The application searches an external knowledge source and supplies relevant information to the LLM as context for its answer.

### 2. Knowledge base
A knowledge base is a collection of information that an application can search. This exercise uses bakery FAQs and policies.

### 3. Embeddings
An embedding represents information as a numerical vector. Similar meanings can be represented by vectors that are close to one another in vector space.

### 4. Vector database
A vector database stores vector representations and supports similarity search.

### 5. ChromaDB
ChromaDB is used to create a collection, store FAQ documents and retrieve relevant documents for a customer question.

### 6. Semantic search
Semantic search finds information based on meaning rather than requiring an exact keyword match.

### 7. Checkpointer and thread ID
The notebook uses LangGraph's `InMemorySaver` checkpointer with thread IDs to associate conversation state with a particular conversation thread while the process is running. In-memory state is not permanent storage across runtime restarts.

## FAQ topics in the notebook
- Delivery charges and delivery area
- Payment methods and advance payment
- Cancellation policy
- Photo cakes and custom designs
- Order notice period
- Eggless cakes
- Allergens
- Cake storage
- Cake messages
- Candles
- Discounts
- Pickup hours

## Practical work
- Create a FAQ dictionary.
- Create or retrieve a ChromaDB collection named `sweet_crumbs_faq`.
- Store FAQ documents using `upsert`.
- Search for relevant documents using a customer question.
- Wrap retrieval in a `search_faq` tool.
- Add the FAQ tool to the bakery agent.
- Use a thread ID and in-memory checkpointer for conversation continuity.

## Expected learning outcome
Understand the basic RAG flow: store knowledge, retrieve relevant information, and provide it to an LLM through a tool.

## Important
The notebook uses an in-memory ChromaDB client and an in-memory checkpointer. These are useful for learning and experimentation but should be replaced with persistent storage for a deployed application. The agent also relies on tools created in the earlier Day 4 notebook cells.
