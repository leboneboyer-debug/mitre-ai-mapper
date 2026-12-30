from sentence_transformers import SentenceTransformer, CrossEncoder
import numpy as np 

# Specific BGE model we are using
MODEL_NAME = "BAAI/bge-small-en-v1.5"

# Model requires a prefix 
QUERY_PREFIX = (
    "Represent this sentence for searching relevant passages: "
)

# Helper Function to add metadata context
def build_embedding_text(technique, include_tactics=False,
                         include_platforms=False, include_data_sources=False,
                         include_procedures=False):

    parts = [
        f"Technique: {technique.name}",
        f"Description: {technique.description}"
    ]

    if include_tactics and technique.tactics:
        parts.append(f"Tactics: {', '.join(technique.tactics)}")

    if include_platforms and technique.platforms:
        parts.append(f"Platforms: {', '.join(technique.platforms)}")

    if include_data_sources and technique.data_sources:
        parts.append(f"Data Sources: {', '.join(technique.data_sources)}")
    
    if include_procedures and technique.procedures:
        parts.append(f"Data Sources: {', '.join(technique.procedures)}")

    return "\n\n".join(parts)

# Encodes and searches techniques using dense sentence embeddings and cosine similarity.
class EmbeddingRetreiver:
    # Initializes the sentence transformer model and empty index state.
    def __init__(self, model_name=MODEL_NAME):
        self.model = SentenceTransformer(model_name)
        self.embeddings = None
        self.techniques = []

    # Encodes and stores normalized embeddings for all provided techniques.
    def index_techniques(self, techniques):
        self.techniques = techniques

        text_d = [
            build_embedding_text(
                technique, 
                include_tactics=True, 
                include_data_sources=True,
                include_procedures=True)
            for technique in techniques
        ]

        self.embeddings = self.model.encode(
            text_d,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True
        )

    # Returns the top-k techniques ranked by dot-product similarity to the prefixed query.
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


