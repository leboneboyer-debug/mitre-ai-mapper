import math
from collections import Counter

from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.tfidf import tokenize

DEFAULT_FIELD_WEIGHTS = {
    "name": 3.0,
    "description": 1.0,
    "tactics": 1.0,
    "platforms": 1.0,
    "data_sources": 1.0,
}

DEFAULT_B_VALUES = {
    "name": 0.75,
    "description": 0.75,
    "tactics": 0.75,
    "platforms": 0.75,
    "data_sources": 0.75,
}

DEFAULT_K1 = 1.5

DEFAULT_FIELDS = ("name", "description")

def _get_field_text(technique: Technique, field: str) -> str:
    value = getattr(technique, field)

    if field == 'description':
        value = value.split(chr(10))[0]

    if isinstance(value, list):
        return " ".join(value)

    return value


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
    def __init__(
        self,
        techniques: list[Technique],
        fields: tuple[str, ...] = DEFAULT_FIELDS,
        field_weights: dict[str, float] | None = None,
        b_values: dict[str, float] | None = None,
        k1: float = DEFAULT_K1,
    ):
        self.techniques = techniques
        self.fields = fields

        self.field_weights = {
            field: (field_weights or DEFAULT_FIELD_WEIGHTS).get(field, 1.0)
            for field in fields
        }

        self.b_values = {
            field: (b_values or DEFAULT_B_VALUES).get(field, 0.75)
            for field in fields
        }

        self.k1 = k1

        self.idf_scores: dict[str, float] = {}
        self.average_lengths = {field: 0.0 for field in fields}

        # term -> [(technique position, weighted term frequency), ...]
        self.postings: dict[str, list[tuple[int, float]]] = {}

        self._build()

    def _build(self) -> None:
        total_docs = len(self.techniques)

        if total_docs == 0:
            return

        # Tokenize each selected field once.
        field_tokens = {
            field: [
                tokenize(_get_field_text(technique, field))
                for technique in self.techniques
            ]
            for field in self.fields
        }

        # Calculate document frequency across all selected fields.
        document_frequencies = Counter()

        for position in range(total_docs):
            document_terms = set()

            for field in self.fields:
                document_terms.update(field_tokens[field][position])

            document_frequencies.update(document_terms)

        self.idf_scores = {
            term: math.log(
                1 + ((total_docs - df + 0.5) / (df + 0.5))
            )
            for term, df in document_frequencies.items()
        }

        # Calculate average length independently for each field.
        self.average_lengths = {
            field: (
                sum(len(tokens) for tokens in field_tokens[field])
                / total_docs
            )
            for field in self.fields
        }

        # Build weighted postings.
        for position in range(total_docs):
            field_frequencies = {
                field: Counter(field_tokens[field][position])
                for field in self.fields
            }

            document_terms = set()

            for frequencies in field_frequencies.values():
                document_terms.update(frequencies)

            for term in document_terms:
                weighted_tf = 0.0

                for field in self.fields:
                    tokens = field_tokens[field][position]
                    frequencies = field_frequencies[field]

                    weighted_tf += _length_normalized_tf(
                        frequencies.get(term, 0),
                        len(tokens),
                        self.average_lengths[field],
                        self.field_weights[field],
                        self.b_values[field],
                    )

                self.postings.setdefault(term, []).append(
                    (position, weighted_tf)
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