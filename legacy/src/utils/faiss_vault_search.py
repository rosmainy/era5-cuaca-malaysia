import os
import faiss
import numpy as np
import yaml
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any, Optional

class FaissVaultSearch:
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2', index_path: str = 'models/faiss_vault_index.bin', metadata_path: str = 'models/vault_metadata.yaml'):
        self.model = SentenceTransformer(model_name)
        self.index_path = index_path
        self.metadata_path = metadata_path
        self.index = None
        self.metadata = []

        if os.path.exists(index_path) and os.path.exists(metadata_path):
            self.load_index()

    def load_index(self):
        self.index = faiss.read_index(self.index_path)
        with open(self.metadata_path, 'r') as f:
            self.metadata = yaml.safe_load(f)

    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        if self.index is None:
            raise ValueError("Index not built or loaded. Please run index builder first.")
        
        query_vector = self.model.encode([query]).astype('float32')
        distances, indices = self.index.search(query_vector, top_k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.metadata):
                res = self.metadata[idx].copy()
                res['score'] = float(distances[0][i])
                results.append(res)
        
        return results

if __name__ == "__main__":
    # Quick test if index exists
    searcher = FaissVaultSearch()
    if searcher.index:
        query = "How to download ERA5 data?"
        results = searcher.search(query)
        for r in results:
            print(f"[{r['score']:.4f}] {r['path']}")
    else:
        print("Index not found. Run scripts/build-faiss-index.py first.")
