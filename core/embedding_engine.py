from sentence_transformers import SentenceTransformer
import numpy as np
import os

class EmbeddingEngine:
    def __init__(self):
        self.model_name = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
        self.model = None
        
    def _load_model(self):
        """Lazy load the model to save memory"""
        if self.model is None:
            self.model = SentenceTransformer(self.model_name)
    
    def create_embedding(self, text: str) -> np.ndarray:
        """Create embedding for given text"""
        self._load_model()
        return self.model.encode([text])[0]
    
    def create_batch_embeddings(self, texts: list) -> np.ndarray:
        """Create embeddings for multiple texts"""
        self._load_model()
        return self.model.encode(texts)