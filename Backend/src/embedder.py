from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    def __init__(self, model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"):
        self.model = SentenceTransformer(model_name)

        
    def generate_embeddings(self, texts):
        embeddings=self.model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=False
        )
        return embeddings


# Initialize model once
embedding_model = EmbeddingModel()


def generate_embeddings(texts):
    return embedding_model.generate_embeddings(texts)
