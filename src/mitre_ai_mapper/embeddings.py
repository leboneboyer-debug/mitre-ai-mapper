from sentence_transformers import SentenceTransformer
import numpy as np 


# Specific BGE model we are using
MODEL_NAME = "BAAI/bge-small-en-v1.5"

# Model requires a prefix 
QUERY_PREFIX = (
    "Represent this sentence for searching relevant passages: "
)

class EmbeddingRetreiver:
    def __init__(self, model_name=MODEL_NAME):
        self.model = SentenceTransformer(model_name)
        self.embeddings = None
        self.techniques = []
    
    def index_techniques(self, techniques):
        self.techniques = techniques

        technique_texts = [
            f"{technique.name}. {technique.description}"
            for technique in techniques
        ]

        self.embeddings = self.model.encode(
            technique_texts,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True
        )

    def search(self, query, top_k=10):

        if self.embeddings is None:
            raise ValueError("Techniques have not been indexed")

        query_embedding = self.model.encode(
            QUERY_PREFIX + query,
            normalize_embeddings=True,
            convert_to_numpy=True
        )

        scores = self.embeddings @ query_embedding
        ranked_indices = np.argsort(scores)[::-1][:top_k]

        return [
            (self.techniques[i], float(scores[i]))
            for i in ranked_indices 
        ]


