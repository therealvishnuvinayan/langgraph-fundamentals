import random
from typing import Literal, TypedDict
from langgraph.graph import END, START, StateGraph


# State
class State(TypedDict):
    graph_state: str


# Nodes


def node_1(state: State) -> State:
    print("--Node 1---")
    return {"graph_state": state["graph_state"] + " I am"}


def node_2(state: State) -> State:
    print("--Node 2---")
    return {"graph_state": state["graph_state"] + " happy!"}


def node_3(state: State) -> State:
    print("--Node 3---")
    return {"graph_state": state["graph_state"] + " sad!"}


# Conditional routing


def decide_mood(state: State) -> Literal["node_2", "node_3"]:
    if random.random() < 0.5:
        return "node_2"

    return "node_3"


# Building graph

builder = StateGraph(State)

# Registering nodes
builder.add_node("node_1", node_1)
builder.add_node("node_2", node_2)
builder.add_node("node_3", node_3)

# Registering edges
builder.add_edge(START, "node_1")
builder.add_conditional_edges("node_1", decide_mood)
builder.add_edge("node_2", END)
builder.add_edge("node_3", END)

# Compile graph
graph = builder.compile()

# Execute graph
response = graph.invoke({"graph_state": "Hello"})

print(response["graph_state"])
