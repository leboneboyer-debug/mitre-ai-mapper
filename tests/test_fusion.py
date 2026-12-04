from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.fusion import (
    reciprocal_rank_fusion,
    weighted_reciprocal_rank_fusion,
)

import math


def test_reciprocal_rank_fusion():
    technique_a = Technique(
        id="T1001",
        name="Technique A",
        description="Test description",
        url="https://example.com",
    )

    technique_b = Technique(
        id="T1002",
        name="Technique B",
        description="Test description 2",
        url="https://example.com",
    )

    technique_c = Technique(
        id="T1003",
        name="Technique C",
        description="Test description",
        url="https://example.com",
    )

    bm25f_results = [technique_a, technique_b, technique_c]

    ngram_results = [technique_a, technique_c, technique_b]

    results = reciprocal_rank_fusion([bm25f_results, ngram_results])

    assert results[0][0].id == "T1001"
    assert len(results) == 3
    assert {technique.id for technique, score in results} == {"T1001", "T1002", "T1003"}


def test_reciprocal_rank_fusion_overlapping_ranking():
    technique_a = Technique(
        id="T1001",
        name="Technique A",
        description="Test description",
        url="https://example.com",
    )

    technique_b = Technique(
        id="T1002",
        name="Technique B",
        description="Test description 2",
        url="https://example.com",
    )

    technique_c = Technique(
        id="T1003",
        name="Technique C",
        description="Test description",
        url="https://example.com",
    )

    bm25f_results = [technique_a, technique_b, technique_c]

    ngram_results = [technique_b, technique_a, technique_c]

    results = reciprocal_rank_fusion([bm25f_results, ngram_results])

    assert {technique.id for technique, score in results} == {"T1001", "T1002", "T1003"}
    assert results[0][1] == results[1][1]  # Score of Tech A == Score of Tech B
    assert results[-1][1] < results[0][1] and results[-1][1] < results[1][1]


def test_reciprocal_rank_fusion_empty_ranking():
    ranked_lists = [[], []]

    results = reciprocal_rank_fusion(ranked_lists)

    assert results == []


def test_reciprocal_rank_fusion_matching_techniques():
    technique_a = Technique(
        id="T1001",
        name="Technique A",
        description="Test description",
        url="https://example.com",
    )

    technique_b = Technique(
        id="T1002",
        name="Technique B",
        description="Test description 2",
        url="https://example.com",
    )

    technique_c = Technique(
        id="T1003",
        name="Technique C",
        description="Test description",
        url="https://example.com",
    )

    bm25f_results = [technique_a, technique_b, technique_c]
    ngram_results = [technique_a, technique_a, technique_c]

    results = reciprocal_rank_fusion([bm25f_results, ngram_results])

    assert {technique.id for technique, score in results} == {"T1001", "T1002", "T1003"}
    assert results[0][1] == 2 / 61


def test_weighted_rrf_equal_weights():
    technique_a = Technique(
        id="T1001",
        name="Technique A",
        description="Test description",
        url="https://example.com",
    )

    technique_b = Technique(
        id="T1002",
        name="Technique B",
        description="Test description",
        url="https://example.com",
    )

    bm25f_results = [technique_a, technique_b]
    ngram_results = [technique_b, technique_a]

    original = reciprocal_rank_fusion([bm25f_results, ngram_results])

    weighted = weighted_reciprocal_rank_fusion(
        [bm25f_results, ngram_results],
        weights=[1.0, 1.0],
    )

    assert [t.id for t, score in weighted] == [t.id for t, score in original]

    # for (_, original_score), (_, weighted_score) in zip(original, weighted):
       # assert math.isclose(original_score, weighted_score)


def test_weighted_rrf_bm25f_has_more_influence():
    technique_a = Technique(
        id="T1001",
        name="Technique A",
        description="Test description",
        url="https://example.com",
    )

    technique_b = Technique(
        id="T1002",
        name="Technique B",
        description="Test description",
        url="https://example.com",
    )

    bm25f_results = [technique_a, technique_b]
    ngram_results = [technique_b, technique_a]

    results = weighted_reciprocal_rank_fusion(
        [bm25f_results, ngram_results],
        weights=[0.7, 0.3],
    )

    assert results[0][0].id == "T1001"


def test_weighted_rrf_deduplicates_techniques():
    technique_a = Technique(
        id="T1001",
        name="Technique A",
        description="Test description",
        url="https://example.com",
    )

    technique_b = Technique(
        id="T1002",
        name="Technique B",
        description="Test description",
        url="https://example.com",
    )

    bm25f_results = [technique_a, technique_b]
    ngram_results = [technique_a, technique_a, technique_b]

    results = weighted_reciprocal_rank_fusion(
        [bm25f_results, ngram_results],
        weights=[0.7, 0.3],
    )

    assert len(results) == 2
    assert results[0][1] == (0.7 / 16) + (0.3 / 16)


def test_weighted_rrf_empty_rankings():
    results = weighted_reciprocal_rank_fusion(
        [[], []],
        weights=[0.7, 0.3],
    )

    assert results == []
