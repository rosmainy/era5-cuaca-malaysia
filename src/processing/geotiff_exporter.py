
import xarray as xr
import rasterio
from rasterio.transform import from_origin
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

class GeoTIFFExporter:
    """
    Export ERA5 NetCDF data to GeoTIFF format with accurate coordinates.
    """
    
    @staticmethod
    def export_nc_to_tiff(nc_path: Path, output_path: Path, variable: str = 'tp') -> Path:
        """
        Convert NetCDF to GeoTIFF.
        
        Args:
            nc_path: Path to input NetCDF file.
            output_path: Path to output GeoTIFF file.
            variable: NetCDF variable to export.
            
        Returns:
            Path to the created GeoTIFF file.
        """
        logger.info(f"Converting {nc_path.name} to GeoTIFF...")
        
        # Load dataset
        ds = xr.open_dataset(nc_path)
        
        if variable not in ds:
            raise ValueError(f"Variable '{variable}' not found in {nc_path}")
            
        data = ds[variable]
        
        # If time dimension exists, take the mean or first slice
        if 'time' in data.dims:
            data = data.mean(dim='time')
            
        # Squeeze any remaining single-dimensional axes (e.g., expver)
        data = data.squeeze()
        
        # If still more than 2D, it might have expver or other dims that squeeze didn't catch
        # or it's a multi-band image. For now, we take the first 2D slice if it's 3D.
        if len(data.shape) > 2:
            logger.warning(f"Data shape is {data.shape}, taking the first 2D slice.")
            # Assume the last two dimensions are lat/lon
            data = data.isel({d: 0 for d in data.dims[:-2]})
            
        # Get coordinates
        lats = data.latitude.values
        lons = data.longitude.values
        
        # Calculate resolution (assumes regular grid)
        res_lat = abs(lats[1] - lats[0]) if len(lats) > 1 else 0.25
        res_lon = abs(lons[1] - lons[0]) if len(lons) > 1 else 0.25
        
        # Define transform (lon_min, lat_max, res_lon, res_lat)
        # NetCDF usually stores lats in descending order (North to South)
        # lons are usually West to East
        transform = from_origin(lons.min(), lats.max(), res_lon, res_lat)
        
        # Write to GeoTIFF
        with rasterio.open(
            output_path,
            'w',
            driver='GTiff',
            height=data.shape[0],
            width=data.shape[1],
            count=1,
            dtype=data.dtype,
            crs='+proj=latlong +datum=WGS84',
            transform=transform,
        ) as dst:
            dst.write(data.values, 1)
            
        logger.info(f"Successfully exported to {output_path}")
        return output_path

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # Example usage:
    # GeoTIFFExporter.export_nc_to_tiff(Path("data/raw/test.nc"), Path("data/processed/test.tif"))
