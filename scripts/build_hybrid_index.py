import os
import pickle
import logging
from pathlib import Path
from typing import Optional, List
from rank_bm25 import BM25Okapi

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# Use environment variables for default paths to avoid hardcoding
DEFAULT_VAULT_PATH = os.getenv('VAULT_PATH', 'knowledge')
DEFAULT_OUTPUT_DIR = os.getenv('MODELS_DIR', 'models')
DEFAULT_INDEX_NAME = os.getenv('BM25_INDEX_NAME', 'bm25_vault_index.pkl')

def build_hybrid_index(vault_path: str = DEFAULT_VAULT_PATH, 
                       output_dir: str = DEFAULT_OUTPUT_DIR,
                       index_name: str = DEFAULT_INDEX_NAME) -> None:
    """Builds a BM25 index for Markdown files in the specified vault path.

    This function reads all .md files from the vault, tokenizes their content,
    creates a BM25 index, and saves it along with metadata to a pickle file.

    Args:
        vault_path: Path to the folder containing Markdown files.
        output_dir: Path to the folder where the index will be saved.
        index_name: Name of the output pickle file.

    Returns:
        None
    """
    vault_p = Path(vault_path)
    if not vault_p.exists():
        logger.error(f"Vault path {vault_p} does not exist.")
        return

    md_files = list(vault_p.glob("**/*.md"))
    
    corpus = []
    metadata = []
    
    logger.info(f"Reading {len(md_files)} documents from {vault_p}...")
    
    for md_file in md_files:
        try:
            content = md_file.read_text(encoding="utf-8")
            # Improved tokenization: lower, strip, and split
            tokens = [t.strip() for t in content.lower().split() if t.strip()]
            corpus.append(tokens)
            metadata.append({
                "path": str(md_file.relative_to(vault_p.parent)),
                "name": md_file.name
            })
        except Exception as e:
            logger.error(f"Error reading {md_file}: {e}")

    if not corpus:
        logger.warning("No documents found to index.")
        return

    logger.info("Building BM25 index...")
    bm25 = BM25Okapi(corpus)
    
    output_p = Path(output_dir)
    output_p.mkdir(parents=True, exist_ok=True)
    
    index_data = {
        "bm25": bm25,
        "corpus": corpus,
        "metadata": metadata,
        "vault_path": str(vault_p.absolute())
    }
    
    index_path = output_p / index_name
    with open(index_path, "wb") as f:
        pickle.dump(index_data, f)
        
    logger.info(f"BM25 index built: {len(corpus)} documents")
    logger.info(f"Saved to: {index_path}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Build BM25 index for the vault.")
    parser.add_argument("--vault", type=str, default=DEFAULT_VAULT_PATH, help="Path to vault")
    parser.add_argument("--output", type=str, default=DEFAULT_OUTPUT_DIR, help="Output directory")
    parser.add_argument("--name", type=str, default=DEFAULT_INDEX_NAME, help="Index filename")
    
    args = parser.parse_args()
    build_hybrid_index(args.vault, args.output, args.name)
