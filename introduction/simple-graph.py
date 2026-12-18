import random
from typing import Literal, TypedDict
from langgraph.graph import END, START, StateGraph

# State

class State(TypedDict):
    graph_state: str

# Nodes

def node_1(state: State) -> State:
    print('--Node 1---')
    return { "graph_state" : state['graph_state'] + " I am"}

def node_2(state: State) -> State:
    print('--Node 2---')
    return { "graph_state" : state['graph_state'] + " happy!"}

def node_3(state: State) -> State:
    print('--Node 3---')
    return { "graph_state" : state['graph_state'] + " sad!"}

state_node = State(graph_state='Hello')
state_node = node_1(state_node)
state_node = node_2(state_node)
state_node = node_3(state_node)
print(state_node['graph_state'])

# Simple Edges

def decide_mood(state) -> Literal['node_2', 'node_3']:

    # Often, we will use state to decide on the next node to visit
    user_input = state['graph_state']

    # Here, lets just do a 50/50 split between nodes 2, 3
    if random.random() < 0.5:

        # 50% of the time, we return Node 2
        return 'node_2'

    # 50% of the time, we return Node 3
    return 'node_3'

