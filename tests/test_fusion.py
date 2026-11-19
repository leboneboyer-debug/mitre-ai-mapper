from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.fusion import reciprocal_rank_fusion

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
    assert results[0][1] == results[1][1] # Score of Tech A == Score of Tech B
    assert results[-1][1] < results[0][1] and results[-1][1] < results[1][1]

def test_reciprocal_rank_fusion_empty_ranking():
    ranked_lists = [
        [],
        []
    ]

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
    assert results[0][1] == 2/61




