from operator import add
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph


def reduce_list(
    left: list[int] | None,
    right: list[int] | None,
) -> list[int]:
    """Combine two lists safely, treating None as an empty list."""

    if left is None:
        left = []

    if right is None:
        right = []

    return left + right


class DefaultState(TypedDict):
    foo: Annotated[list[int], add]


class CustomReducerState(TypedDict):
    foo: Annotated[list[int], reduce_list]


def node_1(state: CustomReducerState) -> CustomReducerState:
    print("--- Node 1 ---")
    return {"foo": [2]}


# Build graph
builder = StateGraph(CustomReducerState)

# Define nodes
builder.add_node("node_1", node_1)

# Define edges
builder.add_edge(START, "node_1")
builder.add_edge("node_1", END)

# Compile graph
graph = builder.compile()


if __name__ == "__main__":
    result = graph.invoke({"foo": [1]})
    print(result)