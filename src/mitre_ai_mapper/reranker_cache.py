import sqlite3
import hashlib
from pathlib import Path


""" 
Creating a persistent cache for the cross-encoder to 
only score a technique-query pair once
"""

class RerankCache:
    def __init__(self, db_path: str | Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self._initialize_database()

    def _initialize_database(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS rerank_scores (
                    query TEXT NOT NULL,
                    technique_id TEXT NOT NULL,
                    category TEXT NOT NULL,
                    model_name TEXT NOT NULL,
                    text_hash TEXT NOT NULL,
                    score REAL NOT NULL,

                    PRIMARY KEY (
                        query,
                        technique_id,
                        model_name,
                        text_hash
                    )
                )
            """)

    @staticmethod
    def hash_text(text:str) -> str:
        return hashlib.sha256(
            text.encode("utf-8")
        ).hexdigest()

    def get_score(
        self,
        query: str,
        technique_id: str,
        category: str,
        model_name: str,
        candidate_text: str
    ) -> float | None:

        text_hash = self.hash_text(candidate_text)

        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute("""
                SELECT score
                FROM rerank_scores
                WHERE query = ?
                  AND technique_id = ?
                  AND category = ?
                  AND model_name = ?
                  AND text_hash = ?
            """, (
                query,
                technique_id,
                category,
                model_name,
                text_hash
            )).fetchone()

        return row[0] if row else None

    def store_score(
        self,
        query: str,
        technique_id: str,
        category: str,
        model_name: str,
        candidate_text: str,
        score: float
    ):
        text_hash = self.hash_text(candidate_text)

        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT OR REPLACE INTO rerank_scores (
                    query,
                    technique_id,
                    category,
                    model_name,
                    text_hash,
                    score
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                query,
                technique_id,
                category,
                model_name,
                text_hash,
                float(score)
            ))
