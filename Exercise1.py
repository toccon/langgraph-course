from typing import TypedDict
from langgraph.graph import StateGraph

# create state 
class AgentState(TypedDict):
    message : str


# create node
def compliment_node(state: AgentState) -> AgentState:
    """Simple node that adds a compliment to the state"""
    state["message"] = state["message"] + ", you're doing an amazing job learning LangGraph!"
    return state

# create graph
graph = StateGraph(AgentState)

# add node
graph.add_node("complimenter", compliment_node)

# add entry
graph.set_entry_point("complimenter")

# add finish
graph.set_finish_point("complimenter")

# compile the graph
app = graph.compile()

# print the graph to the console as text
app.get_graph().print_ascii() 

# invoke the graph
result = app.invoke({"message": "Bob"})
print(result["message"])
