from operator import add
from typing import Annotated, TypedDict

import dotenv
from langgraph.graph import END, START, StateGraph

dotenv.load_dotenv()


class State(TypedDict):
    foo: Annotated[list[int], add]


def node_1(state: State) -> State:
    print("--- Node 1 ---")
    return {"foo": [state["foo"][-1] + 1]}


def node_2(state: State) -> State:
    print("--- Node 2 ---")
    return {"foo": [state["foo"][-1] + 1]}


def node_3(state: State) -> State:
    print("--- Node 3 ---")
    return {"foo": [state["foo"][-1] + 1]}


builder = StateGraph(State)

builder.add_node("node_1", node_1)
builder.add_node("node_2", node_2)
builder.add_node("node_3", node_3)

builder.add_edge(START, "node_1")
builder.add_edge("node_1", "node_2")
builder.add_edge("node_1", "node_3")
builder.add_edge("node_2", END)
builder.add_edge("node_3", END)

graph = builder.compile()


if __name__ == "__main__":
    response = graph.invoke({"foo": [1]})
    print(response)