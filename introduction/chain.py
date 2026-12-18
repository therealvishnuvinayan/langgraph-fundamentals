import dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from langgraph.graph import END, START, MessagesState, StateGraph
from rich import print

dotenv.load_dotenv()


def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


llm = init_chat_model("openai:gpt-5.4-mini")
llm_with_tools = llm.bind_tools([multiply])


# Node
def tool_calling_llm(state: MessagesState):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}


# Build graph
builder = StateGraph(MessagesState)

builder.add_node("tool_calling_llm", tool_calling_llm)

builder.add_edge(START, "tool_calling_llm")
builder.add_edge("tool_calling_llm", END)

graph = builder.compile()


# First invocation
response = graph.invoke({"messages": [HumanMessage(content="Hello")]})

print(response["messages"][-1])


# Second invocation
response = graph.invoke({"messages": [HumanMessage(content="Multiply 2 and 3")]})

print(response["messages"][-1])
