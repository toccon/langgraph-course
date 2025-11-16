from langchain_openai.chat_models.base import ChatOpenAI


from langgraph.graph.state import CompiledStateGraph, StateGraph
from langchain_core.messages.base import BaseMessage
from typing import Any, TypedDict, List, Union
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages: List[Union[HumanMessage, AIMessage]]

llm: ChatOpenAI = ChatOpenAI(
    model="gpt-4o-mini"
)

def process(state: AgentState) -> AgentState:
    """This node will solve the request you input"""
    response: BaseMessage = llm.invoke(input=state['messages'])
    state['messages'].append(AIMessage(content=response.content))
    print(f"\nAI: {response.content}")
    return state

graph: StateGraph = StateGraph(state_schema=AgentState)

graph.add_node("process", process)
graph.add_edge(start_key=START, end_key="process")
graph.add_edge(start_key="process", end_key=END)

agent: CompiledStateGraph = graph.compile()

conversation_history: list[Any] = []
user_input: str = input("Enter your message: ")
while user_input != "exit":
    conversation_history.append(HumanMessage(content=user_input))
    result: dict[str, Any] | Any = agent.invoke(input={"messages":conversation_history})
    conversation_history = result['messages']
    user_input = input("Enter your message: ")

with open(file="logging.txt", mode="w") as file:
    file.write("Your conversation log:\n")
    for message in conversation_history:
        if isinstance(message, HumanMessage):
            file.write(f"You: {message.content}\n")
        elif isinstance(message, AIMessage):
            file.write(f"AI: {message.content}\n")
    file.write("End of conversation.")

print("Conversation logged to logging.txt")