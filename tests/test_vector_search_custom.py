import src.vector_search as vector_search
from src.chatbot import BondedExhibitionChatbot
from src.vector_search import VectorSearchEngine, DummyModel

def test_vector_search_dummy_model_output_type():
    """DummyModel이 numpy 없이도 384차원 벡터를 반환하는지 확인한다."""
    model = DummyModel()
    # 단일 문장
    assert len(model.encode("test", convert_to_numpy=True)) == 384

    # 여러 문장
    res_list = model.encode(["test1", "test2"], convert_to_numpy=True)
    assert [len(vec) for vec in res_list] == [384, 384]

def test_vector_search_engine_initialization_with_empty_faq():
    """FAQ가 비어있을 때 엔진이 정상적으로 초기화되는지 확인한다."""
    engine = VectorSearchEngine([])
    assert engine.faq_items == []
    assert len(engine.embeddings) == 0

def test_vector_search_engine_find_best_match_empty_query():
    """쿼리가 비어있을 때 빈 리스트를 반환하는지 확인한다."""
    engine = VectorSearchEngine([{"question": "Q1", "answer": "A1"}])
    assert engine.find_best_match("") == []
    assert engine.find_best_match("   ") == []

def test_chatbot_answers_when_model_cannot_load(monkeypatch):
    """임베딩 모델을 내려받지 못해도 답변은 계속되고 벡터 검색만 꺼진다."""
    def unavailable(*args, **kwargs):
        raise OSError("model download failed")

    monkeypatch.setattr(vector_search, "HAS_EMBEDDINGS", True)
    monkeypatch.setattr(vector_search, "SentenceTransformer", unavailable)
    chatbot = BondedExhibitionChatbot()
    assert chatbot.process_query("오늘 날씨 어때?")
    assert chatbot.vector_search_enabled is False
