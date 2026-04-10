"""
Radar Data Processor for ERA5 Precipitation.

Aggregates precipitation data by Malaysian state and classifies intensity.
Updated for Session 84 (SICA Phase 2) with Metadata Fingerprinting and Dataclasses.
"""

import logging
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime
from dataclasses import dataclass, field, asdict

import xarray as xr

from .geojson_handler import GeoJSONHandler
from ..utils.constants import COLOR_MAP, INTENSITY_SCALE

logger = logging.getLogger(__name__)

@dataclass
class RadarStateResult:
    """Dataclass for state-level precipitation results (Lesson #246)."""
    state_name: str
    precip_mm: float
    intensity: str
    color: str
    metadata: Dict[str, Any] = field(default_factory=dict)

class RadarProcessor:
    """
    Process ERA5 NetCDF data into radar-like precipitation maps.

    Aggregates grid-level precipitation by Malaysian state boundaries
    and classifies intensity categories with color assignments.

    Attributes:
        geojson_handler: GeoJSONHandler instance for state boundary lookups
        geometries: Cached shapely geometries from the handler
    """

    def __init__(self, geojson_handler: GeoJSONHandler, model_version: str = "1.0.0-v6.0"):
        """
        Initialize radar processor.

        Args:
            geojson_handler: Initialized GeoJSONHandler with state boundaries
            model_version: Version string for metadata fingerprinting
        """
        self.geojson_handler = geojson_handler
        self.geometries = geojson_handler.get_all_geometries()
        self.model_version = model_version
        logger.info(f"RadarProcessor {self.model_version} initialized with {len(self.geometries)} state geometries")

    def load_era5_data(self, netcdf_path: Path) -> xr.Dataset:
        """
        Load ERA5 NetCDF file and extract precipitation data.

        Args:
            netcdf_path: Path to ERA5 NetCDF file

        Returns:
            xarray Dataset with 'tp' variable (total precipitation)

        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If 'tp' variable missing
        """
        logger.info(f"Loading ERA5 data from {netcdf_path}")

        if not netcdf_path.exists():
            raise FileNotFoundError(f"NetCDF file not found: {netcdf_path}")

        try:
            dataset: xr.Dataset = xr.open_dataset(netcdf_path)
        except Exception as e:
            logger.error(f"Failed to open NetCDF file: {e}")
            raise

        # Validate presence of 'tp' variable
        if 'tp' not in dataset:
            available_vars = list(dataset.data_vars)
            raise ValueError(
                f"Expected variable 'tp' (total precipitation) not found. "
                f"Available variables: {available_vars}"
            )

        logger.info(f"Loaded dataset with variables: {list(dataset.data_vars)}")
        logger.info(f"Spatial dimensions: {dataset.dims}")
        return dataset

    @staticmethod
    def _classify_intensity(precip_mm: float) -> str:
        """
        Classify precipitation intensity based on mm value.

        Args:
            precip_mm: Precipitation amount in millimeters

        Returns:
            Intensity category string (e.g., "Light", "Heavy", "Very Heavy")
        """
        for (min_val, max_val), label in INTENSITY_SCALE.items():
            if min_val <= precip_mm < max_val:
                return label

        # Should not reach here with current thresholds
        logger.warning(f"Unexpected precip value {precip_mm} mm")
        return "No Rain"

    @staticmethod
    def get_color(precip_mm: float) -> str:
        """
        Get color based on precipitation levels.

        Args:
            precip_mm: Precipitation amount in millimeters

        Returns:
            Hex color string
        """
        # First classify intensity
        intensity = RadarProcessor._classify_intensity(precip_mm)
        # Then get color from map
        return COLOR_MAP.get(intensity, "#FFFFFF")

    @staticmethod
    def _get_color(intensity: str) -> str:
        """
        Get color for intensity category.

        Args:
            intensity: Intensity label (e.g., "Light", "Heavy", "Very Heavy")

        Returns:
            Hex color string
        """
        return COLOR_MAP.get(intensity, "#FFFFFF")

    def aggregate_by_state(self, dataset: xr.Dataset) -> Dict[str, float]:
        """
        Aggregate precipitation values by state.

        Args:
            dataset: xarray Dataset with 'tp' variable (in meters)

        Returns:
            Dictionary mapping state names to average precipitation in mm

        Note:
            Grid points in the sea (no state match) are skipped.
            ERA5 'tp' is in meters → multiply by 1000 for mm.
            If dataset has a time dimension, average over time first.
        """
        tp = dataset['tp']

        # Convert meters to millimeters
        tp_mm = tp * 1000.0

        logger.info(f"Aggregating precipitation by state")
        logger.info(f"Data range: {float(tp_mm.min()):.3f} to {float(tp_mm.max()):.3f} mm")
        logger.info(f"Dimensions: {list(tp_mm.dims)}")

        # If any dimensions other than latitude/longitude exist, average them (e.g., time, valid_time, number)
        spatial_dims = {'latitude', 'longitude'}
        reduce_dims = [d for d in tp_mm.dims if d not in spatial_dims]
        
        if reduce_dims:
            logger.info(f"Reducing dimensions: {reduce_dims}")
            # Use sum() for precipitation to get Total Daily Accumulation (mm/day)
            # ERA5 'tp' in hourly steps is the amount accumulated over that hour.
            tp_mm = tp_mm.sum(dim=reduce_dims)
            logger.info(f"After reduction (sum) - shape: {tp_mm.shape}")

        # Get coordinate arrays (2D after time processing)
        lats = tp_mm.latitude.values
        lons = tp_mm.longitude.values

        # Accumulate per state
        state_totals: Dict[str, float] = {}
        state_counts: Dict[str, int] = {}

        processed_points = 0
        sea_points = 0

        for lat in lats:
            for lon in lons:
                state_name = self.geojson_handler.point_in_state(lat, lon)

                if state_name is None:
                    sea_points += 1
                    continue

                # Get precipitation value at this grid point
                # xarray indexing: use .sel() for coordinate-based indexing
                try:
                    value = float(tp_mm.sel(latitude=lat, longitude=lon))
                except Exception as e:
                    logger.warning(f"Failed to get value at ({lat}, {lon}): {e}")
                    continue

                state_totals[state_name] = state_totals.get(state_name, 0.0) + value
                state_counts[state_name] = state_counts.get(state_name, 0) + 1
                processed_points += 1

        # Calculate averages
        state_averages: Dict[str, float] = {}
        for state_name in state_totals:
            avg_value = state_totals[state_name] / state_counts[state_name]
            state_averages[state_name] = avg_value

        logger.info(f"Processed {processed_points} grid points across {len(state_averages)} states")
        logger.info(f"Skipped {sea_points} sea points")
        logger.debug(f"State averages: {state_averages}")

        return state_averages

    def validate_spatial_integrity(self, state_averages: Dict[str, float]) -> Dict[str, Any]:
        """
        SICA Phase 3: Spatial-Temporal Integrity and Consistency Analysis.
        Detects outliers and spatial anomalies in precipitation data.
        """
        logger.info("Running SICA Phase 3: Spatial Integrity Validation")
        
        if not state_averages:
            return {"status": "SKIPPED", "reason": "No data"}

        values = list(state_averages.values())
        mean_val = sum(values) / len(values)
        
        # Simple outlier detection (Z-score > 3 or 3x mean for rain)
        anomalies = []
        for state, val in state_averages.items():
            if val > 500: # Extreme rain (>500mm/day is rare even in monsoon)
                anomalies.append({"state": state, "value": val, "type": "EXTREME_OUTLIER"})
            elif val > (mean_val * 2) and val > 50: # Much higher than neighbors
                anomalies.append({"state": state, "value": val, "type": "SPATIAL_ANOMALY"})

        integrity_score = 1.0 - (len(anomalies) / len(state_averages))
        
        return {
            "status": "PASS" if integrity_score > 0.8 else "WARNING",
            "integrity_score": round(integrity_score, 2),
            "anomalies": anomalies,
            "validation_timestamp": datetime.now().isoformat()
        }

    def get_radar_data(self, netcdf_path: Path) -> Dict[str, Dict[str, Any]]:
        """
        Main method: Load ERA5 data and return state-level radar format.

        Args:
            netcdf_path: Path to ERA5 NetCDF file

        Returns:
            Dictionary: {
                state_name: {
                    "precip_mm": float,     # Average precipitation in mm
                    "intensity": str,       # Intensity category
                    "color": str,           # Hex color code
                    "metadata": Dict        # Fingerprinting (Lesson #inbox-junie)
                }
            }

        Raises:
            FileNotFoundError: If NetCDF file missing
            ValueError: If data format invalid
        """
        logger.info(f"Generating radar data for {netcdf_path.name}")

        # Load data
        dataset = self.load_era5_data(netcdf_path)

        # Aggregate by state
        state_averages = self.aggregate_by_state(dataset)

        # SICA Phase 3 Validation
        sica_report = self.validate_spatial_integrity(state_averages)

        # Common metadata for all states in this processing run
        common_metadata = {
            "model_version": self.model_version,
            "processing_timestamp": datetime.now().isoformat(),
            "source_file": netcdf_path.name,
            "aggregation_type": "Daily Total (sum over time)",
            "sica_integrity_status": sica_report["status"],
            "sica_score": sica_report["integrity_score"]
        }

        # Build final result using dataclasses (Lesson #246)
        result: Dict[str, Dict[str, Any]] = {}
        for state_name, precip_mm in state_averages.items():
            intensity = self._classify_intensity(precip_mm)
            color = self._get_color(intensity)

            state_result = RadarStateResult(
                state_name=state_name,
                precip_mm=round(precip_mm, 2),
                intensity=intensity,
                color=color,
                metadata=common_metadata.copy()
            )

            # Convert to dictionary for backward compatibility (Layer 7 dashboard)
            result[state_name] = asdict(state_result)

            logger.debug(
                f"{state_name}: {precip_mm:.2f} mm → {intensity} ({color})"
            )

        logger.info(f"Completed radar data for {len(result)} states")
        return result