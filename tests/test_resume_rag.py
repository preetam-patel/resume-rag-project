from resume_rag import ResumeRAG


def test_rag_initialization():

    rag = ResumeRAG()

    assert rag.collection is not None


def test_embedding_model():

    rag = ResumeRAG()

    assert rag.embedding_model is not None