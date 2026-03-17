"""Static PNG map exporter for precipitation data using matplotlib."""

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional, Tuple

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.colors import LinearSegmentedColormap
from shapely.geometry import shape, MultiPolygon

from src.utils.constants import GEOJSON_PATH, OUTPUT_DIR, COLOR_MAP, MALAYSIA_STATES

logger = logging.getLogger(__name__)


class StaticExporter:
    """Exports static PNG maps showing precipitation by Malaysian state."""

    def __init__(
        self,
        geojson_path: Optional[Path] = None,
        output_dir: Optional[Path] = None
    ) -> None:
        """
        Initialize the StaticExporter.

        Args:
            geojson_path: Path to the Malaysia states GeoJSON file. Defaults to constants.GEOJSON_PATH.
            output_dir: Directory for output PNG files. Defaults to constants.OUTPUT_DIR.
        """
        self.geojson_path = geojson_path or GEOJSON_PATH
        self.output_dir = output_dir or OUTPUT_DIR

        # Ensure output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Load GeoJSON data
        try:
            with open(self.geojson_path, 'r', encoding='utf-8') as f:
                self.geojson_data = json.load(f)
            logger.info(f"Loaded GeoJSON data from {self.geojson_path}")

            # Build state geometry lookup
            self._state_geometries = self._build_state_geometries()
        except Exception as e:
            logger.error(f"Failed to load GeoJSON data: {e}")
            raise

    def _build_state_geometries(self) -> Dict[str, list]:
        """
        Build a dictionary mapping state names to lists of polygon exterior coordinates.

        Returns:
            Dictionary: {state_name: [[(lon, lat), ...], ...]} (list of polygons)
        """
        geometries = {}
        for feature in self.geojson_data['features']:
            state_name = feature['properties'].get('name')
            if not state_name:
                continue

            geom = shape(feature['geometry'])
            polygons = []

            if isinstance(geom, MultiPolygon):
                # Handle MultiPolygon (e.g., Sabah/Sarawak)
                for poly in geom.geoms:
                    polygons.append(list(poly.exterior.coords))
            else:
                # Single Polygon
                polygons.append(list(geom.exterior.coords))

            geometries[state_name] = polygons

        return geometries

    def export_png(
        self,
        state_data: Dict[str, float],
        timestamp: datetime,
        title: Optional[str] = None
    ) -> Path:
        """
        Export a static PNG map showing precipitation by state.

        Args:
            state_data: Dictionary mapping state names to precipitation in mm.
            timestamp: Timestamp for the data (used in title and filename).
            title: Optional custom title. If None, generates default with timestamp.

        Returns:
            Path to the saved PNG file.
        """
        logger.info(f"Exporting PNG map for timestamp {timestamp}")

        # Create figure and axis
        fig, ax = plt.subplots(figsize=(12, 10))
        ax.set_aspect('equal')

        # Plot states
        self._plot_states(ax, state_data)

        # Add colorbar
        self._add_colorbar(fig)

        # Set title
        if title is None:
            title = f"Radar Hujan Malaysia - {timestamp.strftime('%d %B %Y, %H:%M')}"
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)

        # Add state labels (state name at centroid of first polygon)
        self._add_state_labels(ax)

        # Set map bounds (approximate Malaysia bounds)
        ax.set_xlim(98, 120)  # longitude
        ax.set_ylim(-1, 8)    # latitude

        ax.set_xlabel('Longitude')
        ax.set_ylabel('Latitude')
        ax.grid(True, alpha=0.3)

        # Generate filename and save
        filename = self._generate_filename(timestamp)
        output_path = self.output_dir / filename

        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        logger.info(f"Map saved to {output_path}")

        # Close figure to prevent memory leak
        plt.close(fig)

        return output_path

    def _plot_states(self, ax: plt.Axes, state_data: Dict[str, float]) -> None:
        """
        Plot all state polygons on the given axis.

        Args:
            ax: Matplotlib Axes to plot on.
            state_data: Dictionary of state precipitation values (mm).
        """
        for state_name in MALAYSIA_STATES:
            geometries = self._state_geometries.get(state_name)
            if not geometries:
                logger.warning(f"No geometry found for state: {state_name}")
                continue

            # Get precipitation value (default 0.0)
            precip = state_data.get(state_name, 0.0)
            color = self._get_color(precip)

            # Plot each polygon for this state
            for poly_coords in geometries:
                polygon = Polygon(poly_coords, closed=True, edgecolor='black', linewidth=0.5)
                polygon.set_facecolor(color)
                ax.add_patch(polygon)

    def _add_colorbar(self, fig: plt.Figure) -> None:
        """Add a horizontal colorbar below the map."""
        # Create a scalar mappable for the colorbar
        # We'll map the precipitation range [0, 50+] to colors
        bounds = [0, 0.1, 2.5, 10, 50, 100]
        colors = [COLOR_MAP["No Rain"], COLOR_MAP["Light"], COLOR_MAP["Moderate"],
                  COLOR_MAP["Heavy"], COLOR_MAP["Extreme"]]

        cmap = LinearSegmentedColormap.from_list("precip_cmap", colors, N=256)

        # Normalize: 0-100 mm
        norm = plt.Normalize(vmin=0, vmax=100)

        # Add colorbar axis
        cbar_ax = fig.add_axes([0.15, 0.08, 0.7, 0.03])  # [left, bottom, width, height]
        cbar = plt.colorbar(
            plt.cm.ScalarMappable(norm=norm, cmap=cmap),
            cax=cbar_ax,
            orientation='horizontal'
        )
        cbar.set_label('Precipitation (mm)', fontsize=12)
        cbar.set_ticks([0, 10, 20, 30, 40, 50, 75, 100])
        cbar.set_ticklabels(['0', '10', '20', '30', '40', '50', '75', '100+'])

    def _add_state_labels(self, ax: plt.Axes) -> None:
        """
        Add state name labels at approximate centroids.

        Args:
            ax: Matplotlib Axes to add labels to.
        """
        # Define approximate centroids for each state (longitude, latitude)
        # These are rough estimates for label placement
        centroids = {
            "Johor": (103.5, 2.5),
            "Kedah": (100.5, 6.0),
            "Kelantan": (102.0, 5.5),
            "Melaka": (102.3, 2.2),
            "Negeri Sembilan": (102.0, 3.0),
            "Pahang": (103.0, 3.8),
            "Pulau Pinang": (100.4, 5.4),
            "Perak": (101.0, 4.8),
            "Perlis": (100.2, 6.4),
            "Sabah": (116.5, 5.5),
            "Sarawak": (113.0, 2.5),
            "Selangor": (101.4, 3.2),
            "Terengganu": (103.0, 4.8),
            "W.P. Kuala Lumpur": (101.7, 3.15),
            "W.P. Labuan": (115.2, 5.3),
            "W.P. Putrajaya": (101.7, 2.9)
        }

        for state_name, (lon, lat) in centroids.items():
            ax.text(
                lon, lat, state_name,
                fontsize=8, fontweight='bold',
                ha='center', va='center',
                color='black',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.7, edgecolor='none')
            )

    @staticmethod
    def _get_color(precip_mm: float) -> str:
        """
        Get fill color based on precipitation level.

        Args:
            precip_mm: Precipitation in millimeters.

        Returns:
            Hex color string.
        """
        if precip_mm < 0.1:
            return COLOR_MAP["No Rain"]
        elif precip_mm <= 2.5:
            return COLOR_MAP["Light"]
        elif precip_mm <= 10.0:
            return COLOR_MAP["Moderate"]
        elif precip_mm <= 50.0:
            return COLOR_MAP["Heavy"]
        else:
            return COLOR_MAP["Extreme"]

    @staticmethod
    def _generate_filename(timestamp: datetime) -> str:
        """
        Generate filename for the PNG export.

        Args:
            timestamp: Datetime object for the data.

        Returns:
            Filename string in format: radar_hujan_YYYYMMDD_HHMM.png
        """
        return f"radar_hujan_{timestamp.strftime('%Y%m%d_%H%M')}.png"