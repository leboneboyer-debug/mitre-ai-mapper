import numpy as np
from sentence_transformers import CrossEncoder

class TechniqueReranker:
    def __init__(
        self,
        model_name="BAAI/bge-reranker-base",
        device="cpu",
        max_length=512
    ):
        self.model = CrossEncoder(
            model_name,
            max_length=max_length,
            device=device
        )

    def rerank(
        self,
        query: str,
        candidates: list,
        top_n: int = 5
    ) -> list:
        if not candidates:
            return []

        pairs = [
            (
                query,
                f"Technique: {technique.name}\n"
                f"Description: {technique.description.split(chr(10))[0]}"
            )
            for technique, _ in candidates
        ]

        scores = self.model.predict(
            pairs,
            show_progress_bar=False
        )

        reranked = []

        for (technique, wrrf_score), score in zip(candidates, scores):
            reranked.append({
                "technique": technique,
                "wrrf_score": float(wrrf_score),
                "rerank_score": float(score)
            })

        reranked.sort(
            key=lambda x: x["rerank_score"],
            reverse=True
        )

        return reranked[:top_n]