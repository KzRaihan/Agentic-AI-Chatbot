# ==========================================
### Step 1: Import necessary Libraries
# ==========================================
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages

from dotenv import load_dotenv
load_dotenv()


# ==========================================
### Step 2: Initial the LLM
# ==========================================
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.1
)


# ==========================================
### Step 3: Define the State of the Graph
# ==========================================
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


# ==========================================
### Step 5: Define the node of the Graph
# ==========================================
# Node 1: chat_node
def chat_node(state:ChatState):
    # take user query from state
    messages = state['messages']

    # send to the llm
    response = llm.invoke(messages)

    # update and return state
    return {'messages': [response]} 



# ==========================================
### Step 4: Define the Graph with persistence
# ==========================================

checkpoint = MemorySaver()

graph = StateGraph(ChatState)

# add nodes
graph.add_node("chat_node", chat_node)

# add edges
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

# compile
chatbot = graph.compile(checkpointer=checkpoint)
