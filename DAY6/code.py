"""
Day 6 – LangGraph and Intent-Based Routing

Source: agenticAI_Day1_6.ipynb
This file groups the source code cells for this day. Run in Google Colab
in notebook order. Some later days depend on variables/tools created earlier.
Keep API keys in Colab Secrets or environment variables; do not hard-code them.
"""

# ===== Original notebook cell 63 =====
!pip install -q langchain langchain-groq


# ===== Original notebook cell 64 =====
import os
from google.colab import userdata
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")   # LangChain reads it from here

from langchain_groq import ChatGroq
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)


# ===== Original notebook cell 65 =====
from typing import Literal
from pydantic import BaseModel, Field

class Intent(BaseModel):
    intent: Literal["order", "faq", "other"] = Field(
        description="order = wants to buy or book; faq = asks about prices, timings or policies; other = anything else")

classifier = llm.with_structured_output(Intent)        # Day 4: structured output

def handle(message: str) -> str:
    intent = classifier.invoke(message).intent        # 1. sort
    if intent == "order":                             # 2. route
        return take_order(message)
    elif intent == "faq":
        return answer_faq(message)
    else:
        return "I can help with cakes, orders and our policies. What would you like?"


# ===== Original notebook cell 66 =====
from typing_extensions import TypedDict

class BakeryState(TypedDict):
    message: str     # what the customer wrote
    intent: str      # filled in by the classify step
    reply: str       # filled in by whichever path handles it


# ===== Original notebook cell 67 =====
from langgraph.graph import StateGraph, START, END

def classify(state: BakeryState) -> dict:
    return {"intent": classifier.invoke(state["message"]).intent}

def answer_faq(state: BakeryState) -> dict:
    return {"reply": "…answer from search_faq…"}

builder = StateGraph(BakeryState)          # 1. a new graph that uses our state
builder.add_node("classify", classify)     # 2. add the steps
builder.add_node("faq", answer_faq)
builder.add_edge(START, "classify")        # 3. connect them
builder.add_edge("classify", "faq")
builder.add_edge("faq", END)
graph = builder.compile()                  # 4. compile before running

result = graph.invoke({"message": "Do you deliver?"})
print(result["reply"])


# ===== Original notebook cell 68 =====
from IPython.display import Image, display
display(Image(graph.get_graph().draw_mermaid_png()))     # the picture, inside Colab

for step in graph.stream({"message": "Do you deliver?"}, stream_mode="updates"):
    print(step)       # {'classify': {'intent': 'faq'}} then {'faq': {'reply': '...'}}


# ===== Original notebook cell 70 =====
!pip install -q langgraph


# ===== Original notebook cell 71 =====
import os
from google.colab import userdata

# Retrieve the Groq API key from Colab Secrets (add it to the Secrets tab on the left sidebar)
try:
    os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
except Exception:
    print("Please add GROQ_API_KEY to your Colab Secrets.")

# Initialize the LLM with a valid Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# ===== Original notebook cell 72 =====
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langchain.agents import create_agent

class BakeryState(TypedDict):
    message: str
    intent: str
    reply: str

class Intent(BaseModel):
    intent: Literal["order", "faq", "other"] = Field(
        description="order = wants to buy or book cakes; faq = asks about prices, timings or "
                    "policies; other = greetings or anything unrelated to the bakery")

classifier = llm.with_structured_output(Intent)


# ===== Original notebook cell 73 =====
FAQ_PROMPT = """You answer questions for Sweet Crumbs Home Bakery.
Use get_price for prices, is_open for timings and search_faq for policies. Never guess.
If the answer isn't found, say "I'll check with the owner." Under 50 words."""

ORDER_PROMPT = """You take cake orders for Sweet Crumbs Home Bakery.
Use get_price for totals. Before log_order, make sure you have name, item, quantity and
pickup date; ask for anything missing. After saving, read the order back. Under 60 words."""

faq_agent = create_agent(model=llm, tools=[search_faq, get_price, is_open], system_prompt=FAQ_PROMPT)
order_agent = create_agent(model=llm, tools=[get_price, log_order], system_prompt=ORDER_PROMPT)


# ===== Original notebook cell 74 =====
def classify(state: BakeryState) -> dict:
    return {"intent": classifier.invoke(state["message"]).intent}

def ask_agent(agent, message: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": message}]})
    return result["messages"][-1].content

def answer_faq(state: BakeryState) -> dict:
    return {"reply": ask_agent(faq_agent, state["message"])}

def take_order(state: BakeryState) -> dict:
    return {"reply": ask_agent(order_agent, state["message"])}

def other(state: BakeryState) -> dict:
    return {"reply": "Hello from Sweet Crumbs! I can help with cakes, prices, orders and our policies."}

def route(state: BakeryState) -> str:
    return state["intent"]

builder = StateGraph(BakeryState)
builder.add_node("classify", classify)
builder.add_node("faq", answer_faq)
builder.add_node("order", take_order)
builder.add_node("other", other)
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route, {"order": "order", "faq": "faq", "other": "other"})
builder.add_edge("faq", END)
builder.add_edge("order", END)
builder.add_edge("other", END)
graph = builder.compile()

from IPython.display import Image, display
display(Image(graph.get_graph().draw_mermaid_png()))


# ===== Original notebook cell 75 =====
tests = ["Do you deliver to my area?",
         "I'm Ravi, book 2 eggless plum cakes for 24 Dec",
         "Good morning!",
         "Is the plum cake nut-free?"]

for msg in tests:
    print("\nCustomer:", msg)
    for step in graph.stream({"message": msg}, stream_mode="updates"):
        print("  ", step)

