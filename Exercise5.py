from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
import random 

class AgentState(TypedDict):
    player_name: str
    guesses: List[int]
    attempts: int
    lower_bound: int
    upper_bound: int
    target_number: int
    last_guess: int

def setup_node(state: AgentState) -> AgentState:
    """Setup node sets default values in state"""
    state['guesses'] = []
    state['attempts'] = 0
    state['lower_bound'] = 1
    state['upper_bound'] = 20
    state['last_guess'] = 0
    return state

def guess_node(state: AgentState) -> AgentState:
    """System tries to guess the correct number"""
    guess: int = random.randint(state['lower_bound'], state['upper_bound'])
    state['guesses'].append(guess)
    state['attempts'] += 1
    return state

def hint_node(state: AgentState) -> AgentState:
    """Check if the last guess was higher, lower, or equal to the target number"""
    state['last_guess'] = state['guesses'][-1]
    if state['last_guess'] == state['target_number']:
        print("Correct!")
        state['lower_bound'] = state['target_number']
        state['upper_bound'] = state['target_number']
    elif state['last_guess'] < state['target_number']:
        print(f"Target number is higher than {state['last_guess']}!")
        state['lower_bound'] = state['last_guess'] + 1
    elif state['last_guess'] > state['target_number']:
        print(f"Target number is lower than {state['last_guess']}!")
        state['upper_bound'] = state['last_guess'] - 1
    return state

def should_continue(state: AgentState) -> str:
    if state['last_guess'] == state['target_number']:
        return "end"
    elif state['attempts'] >= 5:
        return "end"
    else: 
        return "continue"

graph = StateGraph(AgentState)

graph.add_node("setup", setup_node)
graph.add_edge(START, "setup")

graph.add_node("guess", guess_node)
graph.add_edge("setup", "guess")

graph.add_node("hint", hint_node)
graph.add_edge("guess", "hint")

graph.add_conditional_edges(
    "hint",
    should_continue,
    {
        "continue": "guess",
        "end": END
    }
)

app = graph.compile()
app.get_graph().print_ascii()
result = app.invoke({
    "player_name": "Student",
    "guesses": [],
    "attempts": 0,
    "lower_bound": 1,
    "upper_bound": 20,
    "target_number": 14,
    "last_guess": 0
})
print(result)