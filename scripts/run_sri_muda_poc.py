
import logging
from datetime import datetime
from pathlib import Path
from src.data_sources.era5_api import ERA5Downloader

# Konfigurasi logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("sri_muda_poc")

def run_poc():
    """
    Menjalankan muat turun data ERA5 untuk Disember 2021 (Banjir Sri Muda).
    Ini adalah Proof of Concept (POC) untuk produksi.
    """
    logger.info("Memulakan POC Banjir Sri Muda (Disember 2021)...")
    
    # Tarikh kejadian Banjir Sri Muda: Pertengahan Disember 2021
    # Kita muat turun untuk seluruh bulan Disember 2021
    start_date = datetime(2021, 12, 1)
    end_date = datetime(2021, 12, 31)
    
    try:
        downloader = ERA5Downloader()
        downloaded_files = downloader.download_range(start_date, end_date)
        
        logger.info(f"POC Selesai. Berjaya memuat turun {len(downloaded_files)} fail.")
        for f in downloaded_files:
            logger.info(f"Fail: {f.name}")
            
    except Exception as e:
        logger.error(f"POC Gagal: {e}")
        raise

if __name__ == "__main__":
    run_poc()
