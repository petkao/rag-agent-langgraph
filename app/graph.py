from langgraph.graph import StateGraph

from app.state import RAGState
from app.nodes import rewrite_query, retrieve_docs


builder = StateGraph(RAGState)

builder.add_node("rewrite_query", rewrite_query)
builder.add_node("retrieve_docs", retrieve_docs)

builder.set_entry_point("rewrite_query")

builder.add_edge("rewrite_query", "retrieve_docs")

builder.set_finish_point("retrieve_docs")

graph = builder.compile()