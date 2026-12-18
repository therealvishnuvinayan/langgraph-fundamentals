import random
from typing import Literal, TypedDict

import dotenv
from langchain_core.tracers.langchain import wait_for_all_tracers
from langgraph.graph import END, START, StateGraph

dotenv.load_dotenv()


class State(TypedDict):
    graph_state: str


def node_1(state: State) -> State:
    print("--- Node 1 ---")
    return {"graph_state": state["graph_state"] + " I am"}


def node_2(state: State) -> State:
    print("--- Node 2 ---")
    return {"graph_state": state["graph_state"] + " happy!"}


def node_3(state: State) -> State:
    print("--- Node 3 ---")
    return {"graph_state": state["graph_state"] + " sad!"}


def decide_mood(state: State) -> Literal["node_2", "node_3"]:
    if random.random() < 0.5:
        return "node_2"

    return "node_3"


builder = StateGraph(State)

builder.add_node("node_1", node_1)
builder.add_node("node_2", node_2)
builder.add_node("node_3", node_3)

builder.add_edge(START, "node_1")
builder.add_conditional_edges("node_1", decide_mood)
builder.add_edge("node_2", END)
builder.add_edge("node_3", END)

graph = builder.compile()

try:
    response = graph.invoke(
        {"graph_state": "Hello"},
        config={"run_name": "Simple Mood Graph"},
    )

    print(response)

finally:
    wait_for_all_tracers()