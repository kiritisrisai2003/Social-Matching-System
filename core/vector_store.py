import json
import os
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class VectorStore:
    def __init__(self, storage_path="data/profiles.json"):
        self.profiles = {}
        self.embeddings = {}
        self.storage_path = storage_path
        self.load_from_file()

    def add_profile(self, profile, embedding):
        self.profiles[profile.user_id] = profile
        self.embeddings[profile.user_id] = embedding
        self.save_to_file()

    def get_all_profiles(self):
        return list(self.profiles.values())

    def get_all_embeddings(self):
        return list(self.embeddings.values())

    def get_embedding_by_id(self, user_id):
        return self.embeddings.get(user_id)

    def get_profile_by_id(self, user_id):
        return self.profiles.get(user_id)

    # --- NEW: similarity search ---
    def search_similar(self, query_embedding, top_k=5):
        if not self.embeddings:
            return []

        user_ids = list(self.embeddings.keys())
        embeddings = np.array([self.embeddings[uid] for uid in user_ids])

        # reshape query
        query_embedding = np.array(query_embedding).reshape(1, -1)

        # cosine similarity
        sims = cosine_similarity(query_embedding, embeddings)[0]

        # rank by similarity
        ranked = sorted(zip(user_ids, sims), key=lambda x: x[1], reverse=True)

        # return top k profiles + scores
        results = []
        for uid, score in ranked[:top_k]:
            results.append({"profile": self.profiles[uid], "similarity_score": float(score)})

        return results

    # --- Persistence ---
    def save_to_file(self):
        os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
        data = {
            "profiles": {uid: p.to_dict() for uid, p in self.profiles.items()},
            "embeddings": {uid: e.tolist() for uid, e in self.embeddings.items()},
        }
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def load_from_file(self):
        if not os.path.exists(self.storage_path):
            return
        with open(self.storage_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        from models.user_profile import UserProfile
        for uid, p_dict in data.get("profiles", {}).items():
            self.profiles[uid] = UserProfile(**p_dict)
        for uid, e in data.get("embeddings", {}).items():
            self.embeddings[uid] = np.array(e)
