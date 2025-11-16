from typing import TypedDict, List
from langgraph.graph import StateGraph
import math

class AgentState(TypedDict):
    name: str
    values: List[int]
    operation: str
    result: str

def processor_node(state: AgentState) -> AgentState:
    """Process the list based on the operation"""
    if state['operation'] == "+":
        state["result"] = f"Hi {state['name']}, your answer is: {sum(state['values'])}"
    elif state['operation'] == "*":
        state["result"] = f"Hi {state['name']}, your answer is: {math.prod(state['values'])}"
    else:
        state["result"] = "Unsupported operation"

    return state; 

graph = StateGraph(AgentState)
graph.add_node("processor", processor_node)
graph.set_entry_point("processor")
graph.set_finish_point("processor")

app = graph.compile()
app.get_graph().print_ascii()
result = app.invoke({"name": "Nicholas", "values": [1,2,3,4], "operation": "*", "result": ""})
print(result)