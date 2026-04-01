import os
import faiss
import numpy as np
import yaml
import glob
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any

def build_faiss_index(vault_path: str = 'knowledge', model_name: str = 'all-MiniLM-L6-v2', index_path: str = 'models/faiss_vault_index.bin', metadata_path: str = 'models/vault_metadata.yaml'):
    # 1. Load model
    print(f"Loading model: {model_name}...")
    model = SentenceTransformer(model_name)
    
    # 2. Find all vault files
    vault_files = glob.glob(os.path.join(vault_path, '**/*.md'), recursive=True)
    print(f"Found {len(vault_files)} vault files.")
    
    # 3. Read content and create chunks (simplified: one file = one chunk)
    contents = []
    metadata = []
    
    for file_path in vault_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if content.strip():
                    contents.append(content)
                    metadata.append({
                        'path': file_path,
                        'name': os.path.basename(file_path)
                    })
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            
    # 4. Generate embeddings
    print(f"Generating embeddings for {len(contents)} documents...")
    embeddings = model.encode(contents, show_progress_bar=True).astype('float32')
    
    # 5. Build index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    
    # 6. Save index and metadata
    os.makedirs(os.path.dirname(index_path), exist_ok=True)
    faiss.write_index(index, index_path)
    with open(metadata_path, 'w') as f:
        yaml.dump(metadata, f)
        
    print(f"Index built and saved to {index_path}")
    print(f"Metadata saved to {metadata_path}")

if __name__ == "__main__":
    build_faiss_index()
