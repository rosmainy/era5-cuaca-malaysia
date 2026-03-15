"""
GeoJSON Handler for Malaysia State Boundaries.

Provides point-in-state lookup using shapely geometries.
"""

import json
import logging
from pathlib import Path
from typing import Dict, Optional, Any

import shapely.geometry as sg

from ..utils.constants import GEOJSON_PATH, MALAYSIA_STATES

logger = logging.getLogger(__name__)


class GeoJSONHandler:
    """
    Load and manage Malaysia state boundaries from GeoJSON.

    Provides efficient point-in-polygon queries for precipitation aggregation.

    Attributes:
        geojson_path: Path to the GeoJSON file
        _geometries: Cached dict mapping state names to shapely geometries
    """

    def __init__(self, geojson_path: Optional[Path] = None):
        """
        Initialize GeoJSON handler and load boundaries.

        Args:
            geojson_path: Custom path to GeoJSON file.
                         Defaults to constants.GEOJSON_PATH.
        """
        self.geojson_path = geojson_path or GEOJSON_PATH
        self._geometries: Dict[str, Any] = {}
        self._sorted_boundaries: list[tuple[str, Any]] = []  # sorted by area asc
        self._load()

    def _load(self) -> None:
        """Load GeoJSON file and parse geometries."""
        logger.info(f"Loading GeoJSON from {self.geojson_path}")

        if not self.geojson_path.exists():
            raise FileNotFoundError(f"GeoJSON file not found: {self.geojson_path}")

        with open(self.geojson_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Validate FeatureCollection
        if data.get('type') != 'FeatureCollection':
            raise ValueError("GeoJSON must be a FeatureCollection")

        features = data.get('features', [])
        if len(features) != 16:
            raise ValueError(f"Expected 16 states, found {len(features)}")

        # Parse each feature
        for feature in features:
            props = feature.get('properties', {})
            state_name = props.get('name')

            if not state_name:
                raise ValueError("Feature missing 'name' property")

            geometry = feature.get('geometry')
            if not geometry:
                raise ValueError(f"Feature '{state_name}' missing geometry")

            # Convert to shapely geometry (handles both Polygon and MultiPolygon)
            try:
                shapely_geom = sg.shape(geometry)
                self._geometries[state_name] = shapely_geom
            except Exception as e:
                logger.error(f"Failed to parse geometry for {state_name}: {e}")
                raise

        # Sort by area ascending to prioritize smaller polygons (e.g., federal territories)
        # This ensures enclaves like W.P. Kuala Lumpur (inside Selangor) are checked first
        self._sorted_boundaries = sorted(
            self._geometries.items(),
            key=lambda item: item[1].area
        )

        logger.info(f"Successfully loaded {len(self._geometries)} state boundaries")
        logger.debug(f"Sorted order (smallest first): {[name for name, _ in self._sorted_boundaries]}")

    def get_state_names(self) -> list[str]:
        """
        Get list of all state names.

        Returns:
            List of state name strings (cross-validated with constants.MALAYSIA_STATES)
        """
        states = list(self._geometries.keys())

        # Cross-validate with constants
        if set(states) != set(MALAYSIA_STATES):
            missing = set(MALAYSIA_STATES) - set(states)
            extra = set(states) - set(MALAYSIA_STATES)
            raise ValueError(
                f"State name mismatch. Missing: {missing}, Extra: {extra}"
            )

        return states

    def get_state_boundaries(self) -> Dict[str, Any]:
        """
        Get all state boundaries as shapely geometries.

        Returns:
            Dictionary mapping state names to shapely geometry objects
        """
        return self._geometries.copy()

    def get_all_geometries(self) -> Dict[str, Any]:
        """
        Get all geometries (cached).

        Returns:
            Dictionary mapping state names to shapely geometries
        """
        return self._geometries

    def point_in_state(self, lat: float, lon: float) -> Optional[str]:
        """
        Find which state contains a given point.

        Args:
            lat: Latitude in decimal degrees
            lon: Longitude in decimal degrees

        Returns:
            State name if point is within a state boundary, None if in sea/outside

        Note:
            Shapely Point expects (lon, lat) NOT (lat, lon).
            Points in the sea or outside Malaysia return None.

            Geometries are checked in order of ascending area to ensure
            that smaller polygons (e.g., federal territories within larger
            states) are matched before their enclosing state.
        """
        point = sg.Point(lon, lat)  # CRITICAL: (lon, lat) order

        # Check sorted boundaries (smallest first) to handle enclaves
        for state_name, geometry in self._sorted_boundaries:
            if geometry.contains(point):
                logger.debug(f"Point ({lat}, {lon}) is in {state_name}")
                return state_name

        logger.debug(f"Point ({lat}, {lon}) is not in any state (sea/outside)")
        return None