from typing import TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    age: str
    final: str

def first_node(state: AgentState) -> AgentState:
    """This is the first node of our sequence"""
    state['final'] = f"Hi {state['name']}"
    return state; 

def second_node(state: AgentState) -> AgentState:
    """This is the second node of our sequence"""
    state['final'] = state['final'] + f" You are {state['age']} years old"
    return state

graph = StateGraph(AgentState)
graph.add_node("first", first_node)
graph.add_node("second", second_node)

graph.set_entry_point("first")
graph.add_edge("first", "second") # add edge
graph.set_finish_point("second")

app = graph.compile()
app.get_graph().print_ascii()
result = app.invoke({"name": "nicholas", "age": "27", "final": ""})
print(result)