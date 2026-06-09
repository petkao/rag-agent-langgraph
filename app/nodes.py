from app.state import RAGState


MOCK_DOCUMENTS = [
    {
        "id": "doc_1",
        "title": "LangGraph Overview",
        "content": "LangGraph is a graph-based framework for building stateful AI agents using nodes, edges, and shared state.",
        "source": "internal_notes/langgraph_overview.md",
    },
    {
        "id": "doc_2",
        "title": "RAG Overview",
        "content": "Retrieval-Augmented Generation retrieves relevant documents before generating an answer with an LLM.",
        "source": "internal_notes/rag_overview.md",
    },
    {
        "id": "doc_3",
        "title": "Agent Observability",
        "content": "Production AI agents need tracing, evaluation, logging, retries, and monitoring.",
        "source": "internal_notes/agent_observability.md",
    },
]


def rewrite_query(state: RAGState):
    question = state["question"]

    return {
        "rewritten_question": question
    }


def retrieve_docs(state: RAGState):
    query = state["rewritten_question"].lower()

    matched_docs = []

    for doc in MOCK_DOCUMENTS:
        text = f"{doc['title']} {doc['content']}".lower()

        if any(word in text for word in query.split()):
            matched_docs.append(doc)

    return {
        "documents": matched_docs
    }