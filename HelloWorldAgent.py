from typing import TypedDict
from langgraph.graph import StateGraph

# create AgentState 
class AgentState(TypedDict):
    message : str

# first node
def greeting_node(state: AgentState) -> AgentState:
    """Simple node that adds a greeting message to the state"""
    state['message'] = "Hey " + state["message"] + ", how is your day going?"
    return state

# create graph, add nodes, connections
graph = StateGraph(AgentState)
graph.add_node("greeter", greeting_node)
graph.set_entry_point("greeter") # set the START point to the greeter node
graph.set_finish_point("greeter") # set the END point to after the greeter node

app = graph.compile()
app.get_graph().print_ascii() # print the graph to the console as text

result = app.invoke({"message":"Bob"})
print(result["message"])