from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    age: str
    skills: List[str]
    final: str

def first_node(state: AgentState) -> AgentState:
    """This is the first node of our sequence"""
    state['final'] = f"{state['name']}, welcome to the system!"
    return state; 

def second_node(state: AgentState) -> AgentState:
    """This is the second node of our sequence"""
    state['final'] = state['final'] + f" You are {state['age']} years old!"
    return state

def third_node(state: AgentState) -> AgentState:
    """This is the third node of our sequence"""
    # Format the skills list into a comma-separated string with "and" before the last item
    skills = state['skills']
    if len(skills) == 0:
        skills_formatted = "none"
    elif len(skills) == 1:
        skills_formatted = skills[0]
    else:
        skills_formatted = ", ".join(skills[:-1]) + ", and " + skills[-1]
    
    state['final'] = state['final'] + f" You have skills in: {skills_formatted}!"
    return state

graph = StateGraph(AgentState)
graph.add_node("first", first_node)
graph.add_node("second", second_node)
graph.add_node("third", third_node)

graph.set_entry_point("first")
graph.add_edge("first", "second") # add edge
graph.add_edge("second", "third") # add edge
graph.set_finish_point("third")

app = graph.compile()
app.get_graph().print_ascii()
result = app.invoke({"name": "nicholas", "age": "27", "skills": ["Python", "ML", "LangGraph"], "final": ""})
print(result)