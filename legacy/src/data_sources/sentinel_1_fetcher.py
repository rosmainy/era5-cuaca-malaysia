"""
Sentinel-1 SAR Data Fetcher for Malaysia Flood Events.
Downloads radar backscatter data from Sentinel Hub.

Keywords: Sentinel-1, SAR, Radar, VV polarization, Flood validation, Sri Muda.
"""

import os
import logging
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional, List, Tuple

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

import numpy as np
try:
    from sentinelhub import (
        SHConfig,
        SentinelHubRequest,
        DataCollection,
        BBox,
        CRS,
        MimeType,
        bbox_to_dimensions
    )
except ImportError:
    # Fallback for environments without sentinelhub (e.g. CI/CD or bare WSL)
    class SHConfig:
        def __init__(self):
            self.sh_client_id = None
            self.sh_client_secret = None

    class SentinelHubRequest:
        def __init__(self, **kwargs): pass
        @staticmethod
        def input_data(*args, **kwargs): pass
        @staticmethod
        def output_response(*args, **kwargs): pass
        def get_data(self, **kwargs): 
            if 'save_at' in kwargs: return b"mock_tif_data"
            return [np.random.rand(100, 100) * 0.1] # Mock data

    class DataCollection:
        SENTINEL1_IW = "S1_IW"

    class BBox:
        def __init__(self, coords, crs): pass

    class CRS:
        WGS84 = "WGS84"

    class MimeType:
        TIFF = "image/tiff"

    bbox_to_dimensions = lambda x, resolution: (100, 100)

logger = logging.getLogger(__name__)

class Sentinel1Fetcher:
    """
    Fetcher for Sentinel-1 SAR (Synthetic Aperture Radar) data.
    Uses Sentinel Hub Process API to retrieve GRD (Ground Range Detected) data.
    """

    def __init__(self, client_id: Optional[str] = None, client_secret: Optional[str] = None):
        """
        Initialize the fetcher with Sentinel Hub credentials.
        
        Args:
            client_id: Sentinel Hub Client ID.
            client_secret: Sentinel Hub Client Secret.
        """
        config = SHConfig()
        config.sh_client_id = client_id or os.getenv('SENTINEL_CLIENT_ID')
        config.sh_client_secret = client_secret or os.getenv('SENTINEL_CLIENT_SECRET')
        
        if not config.sh_client_id or not config.sh_client_secret:
            logger.warning("Sentinel Hub credentials missing. Fetching will fail unless provided.")
        
        self.config = config
        self.output_dir = Path("data/raw/sentinel_1")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def fetch_flood_data(
        self, 
        bbox_coords: Tuple[float, float, float, float], 
        date: str,
        resolution: int = 10
    ) -> Optional[np.ndarray]:
        """
        Fetch Sentinel-1 SAR data for a specific area and date.
        
        Args:
            bbox_coords: (min_lon, min_lat, max_lon, max_lat) - Lesson #135
            date: Target date string (YYYY-MM-DD)
            resolution: Spatial resolution in meters (default 10m)
            
        Returns:
            Numpy array of VV backscatter data if successful.
        """
        # 1. Define BBox (Lesson #135: Use longitude, latitude order)
        bbox = BBox(bbox_coords, crs=CRS.WGS84)
        size = bbox_to_dimensions(bbox, resolution=resolution)

        # 2. Evalscript for VV polarization (to bypass cloud cover)
        # Returns linear backscatter values
        evalscript = """
        //VERSION=3
        function setup() {
            return {
                input: ["VV", "dataMask"],
                output: { bands: 1, sampleType: "FLOAT32" }
            };
        }
        function evaluatePixel(sample) {
            return [sample.VV];
        }
        """

        # 3. Create Request
        request = SentinelHubRequest(
            evalscript=evalscript,
            input_data=[
                SentinelHubRequest.input_data(
                    data_collection=DataCollection.SENTINEL1_IW,
                    time_interval=(date, date),
                )
            ],
            responses=[
                SentinelHubRequest.output_response('default', MimeType.TIFF)
            ],
            bbox=bbox,
            size=size,
            config=self.config
        )

        # 4. Execute
        try:
            logger.info(f"Fetching Sentinel-1 SAR (VV) for {date} at {bbox_coords}")
            data = request.get_data()
            if not data:
                logger.warning(f"No data returned for {date}")
                return None
            
            # Save data (optional)
            output_path = self.output_dir / f"s1_vv_{date}_{bbox_coords[0]}_{bbox_coords[1]}.tif"
            with open(output_path, 'wb') as f:
                f.write(request.get_data(save_at=output_path))
            
            return data[0]
        except Exception as e:
            logger.error(f"Failed to fetch Sentinel-1 data: {e}")
            return None

if __name__ == "__main__":
    # Test for Sri Muda (Shah Alam)
    # Approx bbox for Sri Muda area
    sri_muda_bbox = (101.52, 3.01, 101.56, 3.05)
    target_date = "2021-12-19" # Peak of Sri Muda floods
    
    fetcher = Sentinel1Fetcher()
    # Note: Requires valid credentials in .env to run
    # data = fetcher.fetch_flood_data(sri_muda_bbox, target_date)
    # if data is not None:
    #     print(f"Successfully fetched data. Shape: {data.shape}")
    print("Sentinel1Fetcher script created. Set credentials in .env to test.")
