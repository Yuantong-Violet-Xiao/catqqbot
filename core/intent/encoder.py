from sentence_transformers import SentenceTransformer

class SentenceEncoder:
    def __init__(self, model_path: str):
        self.model = SentenceTransformer(model_path)

    def encode(self, texts, normalize=True):
        return self.model.encode(texts, normalize_embeddings=normalize)