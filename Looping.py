from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
import random

class AgentState(TypedDict):
    name: str
    numbers: List[int]
    counter: int

def greeting_node(state: AgentState) -> AgentState:
    """Greeting node"""
    state['name'] = f"Hi there, {state['name']}"
    state['counter'] = 0
    return state

def random_node(state: AgentState) -> AgentState:
    """Random node generates a random number from 0 to 10"""
    state['numbers'].append(random.randint(0, 10))
    state['counter'] += 1
    return state

def should_continue(state: AgentState) -> str:
    if(state['counter'] >= 5):
        return "done"
    else:
        return "loop"

graph = StateGraph(AgentState)

graph.add_node("greet", greeting_node)
graph.add_edge(START, "greet")

graph.add_node("random", random_node)
graph.add_edge("greet", "random")

# a loop is just a conditional edge to its own node
graph.add_conditional_edges(
    "random",
    should_continue,
    {
        "done":END,
        "loop": "random" #self-loop back to same node
    }
)
app = graph.compile()
#app.get_graph().print_ascii()
result = app.invoke({"name":"nicholas", "numbers": [], "counter":0})
print(result)