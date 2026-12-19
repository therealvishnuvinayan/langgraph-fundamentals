from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    foo: int

def node_1(state):
    print('--node1--')
    return {'foo': state['foo'] + 1}

#Build graph
builder = StateGraph(State)
builder.add_node('node_1', node_1)

#Logic
builder.add_edge(START, 'node_1')
builder.add_edge('node_1', END)

#add
graph = builder.compile()

#view
result = graph.invoke({'foo': 1})
print(result)