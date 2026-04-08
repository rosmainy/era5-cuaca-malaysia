
import logging
from pathlib import Path
from src.processing.geotiff_exporter import GeoTIFFExporter

# Konfigurasi logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("conversion_audit")

def run_audit():
    """
    Menjalankan audit pertukaran NetCDF ke GeoTIFF untuk POC Banjir Sri Muda.
    """
    logger.info("Memulakan Audit Pertukaran NetCDF ke GeoTIFF...")
    
    raw_dir = Path("data/raw")
    processed_dir = Path("data/processed")
    processed_dir.mkdir(parents=True, exist_ok=True)
    
    # Pilih fail NetCDF untuk audit (contoh: 18 Disember 2021, kemuncak banjir)
    nc_file = raw_dir / "era5_precip_20211218.nc"
    tiff_file = processed_dir / "era5_precip_20211218.tif"
    
    if not nc_file.exists():
        logger.error(f"Fail NetCDF tidak dijumpai: {nc_file}")
        return
        
    try:
        # Jalankan pertukaran
        GeoTIFFExporter.export_nc_to_tiff(nc_file, tiff_file)
        
        # Verifikasi kewujudan fail GeoTIFF
        if tiff_file.exists():
            size = tiff_file.stat().st_size
            logger.info(f"Audit Berjaya. GeoTIFF dicipta: {tiff_file} ({size:,} bytes)")
        else:
            logger.error("Fail GeoTIFF gagal dicipta.")
            
    except Exception as e:
        logger.error(f"Audit Gagal: {e}")
        raise

if __name__ == "__main__":
    run_audit()
