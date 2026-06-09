from app.graph import graph


def test_graph_retrieves_docs():
    result = graph.invoke(
        {
            "question": "What is LangGraph?",
            "rewritten_question": "",
            "documents": [],
            "answer": "",
            "citations": [],
            "confidence": 0.0,
            "needs_retry": False,
        }
    )

    print(result)

    assert result["rewritten_question"] == "What is LangGraph?"
    assert len(result["documents"]) > 0