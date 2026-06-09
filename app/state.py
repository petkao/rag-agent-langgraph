from typing import TypedDict, List, Dict, Any


class RAGState(TypedDict):
    """
    Shared state passed between LangGraph nodes.
    """

    question: str
    rewritten_question: str

    documents: List[Dict[str, Any]]

    answer: str

    citations: List[str]

    confidence: float

    needs_retry: bool