import dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

dotenv.load_dotenv()


def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


def divide(a: int, b: int) -> float:
    """Divide two integers."""
    return a / b


tools = [add, multiply, divide]

llm = init_chat_model("openai:gpt-5.4-mini")
llm_with_tools = llm.bind_tools(tools)

# System message
system_message = SystemMessage(
    content="You are a helpful assistant tasked with performing arithmetic on a set of inputs. Use the available tools for calculations."
)


# Node
def assistant(state: MessagesState):
    return {
        "messages": [
            llm_with_tools.invoke([system_message] + state["messages"])
        ]
    }


# Graph
builder = StateGraph(MessagesState)

# Define nodes
builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode(tools))

# Define edges
builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant", tools_condition)
builder.add_edge("tools", "assistant")

react_graph = builder.compile()


if __name__ == "__main__":
    response = react_graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Add 3 and 4. Multiply the result by 2. Then divide the result by 5."
                )
            ]
        }
    )

    for message in response["messages"]:
        message.pretty_print()