
import pytest

from mitre_ai_mapper.reranker_cache import RerankCache


@pytest.fixture
def cache(tmp_path):
    """Create a temporary SQLite database for each test."""
    db_path = tmp_path / "rerank_scores.db"
    return RerankCache(db_path)


def test_database_initialization(cache):
    """Verify that the database file and table are created."""
    assert cache.db_path.exists()

    import sqlite3

    with sqlite3.connect(cache.db_path) as conn:
        result = conn.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
              AND name = 'rerank_scores'
        """).fetchone()

    assert result is not None


def test_store_and_retrieve_score(cache):
    """Verify that a stored score can be retrieved."""
    query = "Extract passwords from memory"
    technique_id = "T1003"
    model_name = "BAAI/bge-reranker-base"
    candidate_text = "Technique: Credential Dumping"

    cache.store_score(
        query,
        technique_id,
        model_name,
        candidate_text,
        0.91
    )

    result = cache.get_score(
        query,
        technique_id,
        model_name,
        candidate_text
    )

    assert result == pytest.approx(0.91)


def test_missing_score_returns_none(cache):
    """Verify that an unknown cache entry returns None."""
    result = cache.get_score(
        "Unknown query",
        "T1003",
        "BAAI/bge-reranker-base",
        "Some candidate text"
    )

    assert result is None


def test_different_queries_have_separate_scores(cache):
    """Verify that scores are isolated by query."""
    model = "BAAI/bge-reranker-base"
    text = "Technique: Credential Dumping"

    cache.store_score("Query A", "T1003", model, text, 0.91)

    result = cache.get_score("Query B", "T1003", model, text)

    assert result is None


def test_different_techniques_have_separate_scores(cache):
    """Verify that scores are isolated by technique ID."""
    query = "Extract passwords from memory"
    model = "BAAI/bge-reranker-base"
    text = "Technique: Credential Dumping"

    cache.store_score(query, "T1003", model, text, 0.91)

    result = cache.get_score(query, "T1081", model, text)

    assert result is None


def test_different_models_have_separate_scores(cache):
    """Verify that scores are isolated by model name."""
    query = "Extract passwords from memory"
    text = "Technique: Credential Dumping"

    cache.store_score(
        query, "T1003", "BAAI/bge-reranker-base", text, 0.91
    )

    result = cache.get_score(
        query, "T1003", "another-reranker", text
    )

    assert result is None


def test_changed_candidate_text_does_not_reuse_score(cache):
    """Verify that changing candidate text creates a separate entry."""
    query = "Extract passwords from memory"
    model = "BAAI/bge-reranker-base"

    original_text = "Technique: Credential Dumping"
    enriched_text = (
        "Technique: Credential Dumping\n"
        "Tactics: Credential Access"
    )

    cache.store_score(
        query, "T1003", model, original_text, 0.91
    )

    result = cache.get_score(
        query, "T1003", model, enriched_text
    )

    assert result is None


def test_score_persists_after_reopening_database(tmp_path):
    """Verify that scores survive closing and reopening the cache."""
    db_path = tmp_path / "rerank_scores.db"

    cache1 = RerankCache(db_path)

    cache1.store_score(
        "Extract passwords from memory",
        "T1003",
        "BAAI/bge-reranker-base",
        "Technique: Credential Dumping",
        0.91
    )

    # Create a new cache instance using the same database file.
    cache2 = RerankCache(db_path)

    result = cache2.get_score(
        "Extract passwords from memory",
        "T1003",
        "BAAI/bge-reranker-base",
        "Technique: Credential Dumping"
    )

    assert result == pytest.approx(0.91)
