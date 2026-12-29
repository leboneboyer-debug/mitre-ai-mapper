
from sentence_transformers import CrossEncoder

from mitre_ai_mapper.reranker_cache import RerankCache
import time 


class TechniqueReranker:
    def __init__(
        self,
        model_name="BAAI/bge-reranker-base",
        device="cpu",
        max_length=512,
        cache: RerankCache | None = None
    ):
        self.model_name = model_name
        self.cache = cache

        self.model = CrossEncoder(
            model_name,
            max_length=max_length,
            device=device
        )

        self.reset_stats()

    def reset_stats(self):
        self.stats = {
            "cache_hits": 0,
            "cache_misses": 0,
            "inference_count": 0,
            "inference_calls": 0,
            "inference_time": 0.0
        }

    def get_stats(self):
        return self.stats.copy()

    @staticmethod
    def _build_candidate_text(technique, include_tactics=False,
                              include_platforms=False, include_data_sources=False) -> str:
        parts = [
            f"Technique: {technique.name}",
            f"Description: {technique.description.split(chr(10))[0]}"
        ]

        if include_tactics and technique.tactics:
            parts.append(f"Tactics: {', '.join(technique.tactics)}")

        if include_platforms and technique.platforms:
            parts.append(f"Platforms: {', '.join(technique.platforms)}")

        if include_data_sources and technique.data_sources:
            parts.append(f"Data Sources: {', '.join(technique.data_sources)}")

        return "\n\n".join(parts)

    def rerank(
        self,
        query: str,
        candidates: list,
        top_n: int = 5,
        category: str | None = None
    ) -> list:
        if not candidates:
            return []

        rerank_scores = [None] * len(candidates)
        missing_indices = []
        missing_pairs = []

        # 1. Look up previously calculated scores.
        for i, (technique, _) in enumerate(candidates):

            candidate_text = self._build_candidate_text(technique, include_tactics=True)

            cached_score = None

            if self.cache is not None:
                cached_score = self.cache.get_score(
                    query=query,
                    technique_id=technique.id,
                    category=category,
                    model_name=self.model_name,
                    candidate_text=candidate_text
                )

            if cached_score is not None:
                self.stats["cache_hits"] += 1
                rerank_scores[i] = cached_score

            else:
                self.stats["cache_misses"] += 1
                missing_indices.append(i)
                missing_pairs.append((query, candidate_text))

        # 2. Run inference only on candidates missing from the cache.
        if missing_pairs:

            start_time = time.perf_counter()

            new_scores = self.model.predict(
                missing_pairs,
                show_progress_bar=False
            )

            self.stats["inference_time"] += (
                time.perf_counter() - start_time
            )

            self.stats["inference_calls"] += 1
            self.stats["inference_count"] += len(missing_pairs)

            # 3. Save newly calculated scores.
            for index, score in zip(missing_indices, new_scores):

                score = float(score)
                rerank_scores[index] = score

                if self.cache is not None:
                    technique = candidates[index][0]

                    candidate_text = self._build_candidate_text(
                        technique
                    )

                    self.cache.store_score(
                        query=query,
                        technique_id=technique.id,
                        category=category,
                        model_name=self.model_name,
                        candidate_text=candidate_text,
                        score=score
                    )

        # 4. Reconstruct the original result format.
        reranked = []

        for (technique, wrrf_score), score in zip(
            candidates,
            rerank_scores
        ):
            reranked.append({
                "technique": technique,
                "wrrf_score": float(wrrf_score),
                "rerank_score": float(score)
            })

        # 5. Sort by cross-encoder score.
        reranked.sort(
            key=lambda x: x["rerank_score"],
            reverse=True
        )

        return reranked[:top_n]