from langgraph.graph.state import StateGraph
from langchain_core.messages.system import SystemMessage
from langchain_core.messages import HumanMessage
from langchain_core.runnables.base import Runnable
from langchain_core.language_models.base import LanguageModelInput
from langchain_core.messages.base import BaseMessage
from langchain_core.tools.base import BaseTool
from typing import Annotated, Any, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage # The foundational class for all message types in LangGraph
from langchain_core.messages import ToolMessage # Passes data back to LLM after it calls a tool such as the content and the tool_call_id 
from langchain_core.messages import SystemMessage # Message for providing instructions to the LLM
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode 

load_dotenv()

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

@tool
def add(a:int, b:int) -> int:
    """This is an addition function that adds 2 numbers together"""
    return a+b

@tool
def subtract(a:int, b:int) -> int:
    """This is a subtraction function that subtracts 2 numbers together"""
    return a-b

@tool
def multiply(a:int, b:int) -> int:
    """This is a multiplication function that multiplies 2 numbers together"""
    return a*b

tools: list[BaseTool] = [add, subtract, multiply] # define list of tools 
model: Runnable[LanguageModelInput, BaseMessage] = ChatOpenAI(model="gpt-4o-mini").bind_tools(tools) # bind tools to model

def model_call(state: AgentState) -> AgentState:
    system_prompt: SystemMessage = SystemMessage(content=
    "You are my AI assistant, please answer my query to the best of your ability."
    )
    response: BaseMessage = model.invoke(input=[system_prompt, *state["messages"]])
    return {"messages": [response]}

def should_contine(state: AgentState) -> str:
    messages: Sequence[BaseMessage] = state["messages"]
    last_message: BaseMessage = messages[-1]
    if getattr(last_message, "tool_calls", None):
        return "continue"
    else:
        return "end"

graph: StateGraph[AgentState, None, AgentState, AgentState] = StateGraph(AgentState)
graph.add_node("our_agent", model_call)

tool_node = ToolNode(tools=tools)
graph.add_node("tools", tool_node)

graph.add_edge(start_key=START, end_key="our_agent")

graph.add_conditional_edges(
    source="our_agent",
    path=should_contine,
    path_map={
        "continue":"tools",
        "end": END
    }
)

graph.add_edge(start_key="tools", end_key="our_agent")

app = graph.compile()

def print_stream(stream):
    for s in stream:
        message = s["messages"][-1]
        if isinstance(message, tuple):
            print(message)
        else:
            message.pretty_print()

# Create a proper AgentState with the correct message type
agent_state: AgentState = {"messages": [HumanMessage(content="Add 3 + 4, then multiply the result by 6. Also, tell me a joke.")]}
print_stream(stream=app.stream(input=agent_state, stream_mode="values"))