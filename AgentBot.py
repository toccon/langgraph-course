from typing import TypedDict, List
import os
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages: List[HumanMessage]

# Use environment variables with defaults
model_name = os.environ.get("MODEL_NAME", "gpt-4o-mini")
temperature = float(os.environ.get("TEMPERATURE", 0.7))

llm = ChatOpenAI(
    model=model_name,
    temperature=temperature
)

def process(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    print(f"\nAI: {response.content}")
    return state

graph = StateGraph(AgentState)

graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)

agent = graph.compile()

user_input = input("Enter your message: ")
while user_input != "exit":
    agent.invoke({"messages":[HumanMessage(user_input)]})
    user_input = input("Enter your message: ")