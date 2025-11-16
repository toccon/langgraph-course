from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    number1: int
    operation: str
    number2: int
    finalNumber: int
    number3: int
    operation2: str
    number4: int
    finalNumber2: int

def adder(state: AgentState) -> AgentState:
    """This node adds two numbers together"""
    state["finalNumber"] = state["number1"] + state["number2"]
    return state

def subtractor(state: AgentState) -> AgentState:
    """This node subtracts two numbers together"""
    state["finalNumber"] = state["number1"] - state["number2"]
    return state

def adder2(state: AgentState) -> AgentState:
    """This node adds two numbers together"""
    state["finalNumber2"] = state["number3"] + state["number4"]
    return state

def subtractor2(state: AgentState) -> AgentState:
    """This node subtracts two numbers together"""
    state["finalNumber2"] = state["number3"] - state["number4"]
    return state

def decide_next_node(state: AgentState) -> str:
    """This node decides which node to route to"""
    if state["operation"] == "+":
        return "addition_operation"
    elif state["operation"] == "-":
        return "subtraction_operation"
    else:
        raise ValueError("Invalid operation")

def decide_next_node2(state: AgentState) -> str:
    """This node decides which node to route to"""
    if state["operation2"] == "+":
        return "addition_operation2"
    elif state["operation2"] == "-":
        return "subtraction_operation2"
    else:
        raise ValueError("Invalid operation")

graph = StateGraph(AgentState)

graph.add_node("router", lambda state:state) # defining this as a passthrough function, but this could be a real function
graph.add_edge(START, "router")

graph.add_node("add_node", adder)
graph.add_node("subtract_node", subtractor)

# Can onnect conditional edges directly from START
# Edges are conditional, not nodes 
graph.add_conditional_edges(
    "router",
    decide_next_node,
    {
        # Edge:Node
        "addition_operation": "add_node",
        "subtraction_operation": "subtract_node"
    }
)

graph.add_node("router2", lambda state:state) # defining this as a passthrough function, but this could be a real function

graph.add_edge("add_node", "router2")
graph.add_edge("subtract_node", "router2")

graph.add_node("add_node2", adder2)
graph.add_node("subtract_node2", subtractor2)

graph.add_conditional_edges(
    "router2",
    decide_next_node2,
    {
        # Edge:Node
        "addition_operation2": "add_node2",
        "subtraction_operation2": "subtract_node2"
    }
)

graph.add_edge("add_node2", END)
graph.add_edge("subtract_node2", END)

app = graph.compile()
app.get_graph().print_ascii()
result = app.invoke({"number1":10, "operation":"+", "number2":20, "finalNumber":0, "number3": 50, "operation2": "-", "number4": 5, "finalNumber2":0})
print(result)