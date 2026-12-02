import math
from collections import Counter

from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.tfidf import tokenize

DEFAULT_FIELD_WEIGHTS = {"name": 3.0, "description": 1.0}
DEFAULT_B_VALUES = {"name": 0.75, "description": 0.75}
DEFAULT_K1 = 1.5


def _length_normalized_tf(
    term_frequency: int,
    field_length: int,
    average_length: float,
    weight: float,
    b: float,
) -> float:
    # Same arithmetic as the per-field part of calculate_bm25f_term_frequency
    if average_length == 0:
        return 0.0

    denominator = 1 - b + (b * (field_length / average_length))

    return (weight * term_frequency) / denominator


class BM25FIndex:
    """
    BM25F index over technique names and descriptions.

    Everything that depends only on the corpus (tokenization, IDF, average
    field lengths and each technique's weighted term frequencies) is computed
    once in __init__. A search then tokenizes only the query.

    Produces the same results as search_techniques_bm25f, which re-does all
    of that work on every query.
    """

    def __init__(
        self,
        techniques: list[Technique],
        field_weights: dict[str, float] | None = None,
        b_values: dict[str, float] | None = None,
        k1: float = DEFAULT_K1,
    ):
        self.techniques = techniques
        self.field_weights = field_weights or DEFAULT_FIELD_WEIGHTS
        self.b_values = b_values or DEFAULT_B_VALUES
        self.k1 = k1

        self.idf_scores: dict[str, float] = {}
        self.average_lengths: dict[str, float] = {"name": 0.0, "description": 0.0}

        # term -> [(technique position, weighted term frequency), ...]
        self.postings: dict[str, list[tuple[int, float]]] = {}

        self._build()

    def _build(self) -> None:
        total_docs = len(self.techniques)

        if total_docs == 0:
            return

        # IDF is computed over name + description as one string, matching
        # search_techniques_bm25f
        document_frequencies: Counter[str] = Counter()

        for technique in self.techniques:
            combined = f"{technique.name} {technique.description}"
            document_frequencies.update(set(tokenize(combined)))

        self.idf_scores = {
            term: math.log(1 + ((total_docs - df + 0.5) / (df + 0.5)))
            for term, df in document_frequencies.items()
        }

        # Each field is tokenized once
        name_tokens = [tokenize(technique.name) for technique in self.techniques]
        description_tokens = [
            tokenize(technique.description) for technique in self.techniques
        ]

        self.average_lengths = {
            "name": sum(len(tokens) for tokens in name_tokens) / total_docs,
            "description": sum(len(tokens) for tokens in description_tokens)
            / total_docs,
        }

        for position, (name, description) in enumerate(
            zip(name_tokens, description_tokens)
        ):
            name_frequencies = Counter(name)
            description_frequencies = Counter(description)

            for term in set(name_frequencies) | set(description_frequencies):
                name_part = _length_normalized_tf(
                    name_frequencies.get(term, 0),
                    len(name),
                    self.average_lengths["name"],
                    self.field_weights["name"],
                    self.b_values["name"],
                )

                description_part = _length_normalized_tf(
                    description_frequencies.get(term, 0),
                    len(description),
                    self.average_lengths["description"],
                    self.field_weights["description"],
                    self.b_values["description"],
                )

                self.postings.setdefault(term, []).append(
                    (position, name_part + description_part)
                )

    def score(self, query: str) -> list[float]:
        """BM25F score of every technique for the query, in corpus order."""
        scores = [0.0] * len(self.techniques)

        for term in set(tokenize(query)):
            idf = self.idf_scores.get(term, 0.0)

            for position, bm25f_tf in self.postings.get(term, []):
                saturated = ((self.k1 + 1) * bm25f_tf) / (self.k1 + bm25f_tf)
                scores[position] += idf * saturated

        return scores

    def search(self, query: str) -> list[Technique]:
        """Techniques with a positive score, best first."""
        scores = self.score(query)

        scored_techniques = list(zip(self.techniques, scores))

        # Stable sort, so ties keep corpus order like the non-indexed version
        scored_techniques.sort(key=lambda item: item[1], reverse=True)

        return [technique for technique, score in scored_techniques if score > 0]
