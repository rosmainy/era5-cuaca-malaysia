import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional, Any

import folium
from src.utils.constants import (
    MALAYSIA_CENTER,
    DEFAULT_ZOOM,
    COLOR_MAP,
    OUTPUT_DIR
)

logger = logging.getLogger(__name__)

class MapGenerator:
    """Generates interactive maps for precipitation data using Folium."""

    def __init__(self, geojson_path: Path):
        """
        Initialize the MapGenerator.

        Args:
            geojson_path: Path to the Malaysia states GeoJSON file.
        """
        try:
            with open(geojson_path, 'r', encoding='utf-8') as f:
                self.geojson_data = json.load(f)
            logger.info(f"Loaded GeoJSON data from {geojson_path}")
        except Exception as e:
            logger.error(f"Failed to load GeoJSON data: {e}")
            raise

    def create_precipitation_map(
        self, 
        state_precip: Dict[str, float], 
        title: str = "Radar Hujan Malaysia"
    ) -> folium.Map:
        """
        Create a Folium map showing precipitation by state.

        Args:
            state_precip: Dictionary mapping state names to precipitation in mm.
            title: Title for the map.

        Returns:
            A folium.Map object.
        """
        m = folium.Map(
            location=MALAYSIA_CENTER,
            zoom_start=DEFAULT_ZOOM,
            tiles="CartoDB positron"
        )

        def style_function(feature):
            state_name = feature['properties'].get('name')
            precip = state_precip.get(state_name, 0.0)
            return {
                'fillColor': self._get_color(precip),
                'color': 'black',
                'weight': 1,
                'fillOpacity': 0.7
            }

        # Add GeoJSON layer
        geo_json = folium.GeoJson(
            self.geojson_data,
            style_function=style_function,
            tooltip=folium.GeoJsonTooltip(
                fields=['name'],
                aliases=['Negeri:'],
                localize=True,
                sticky=False,
                labels=True,
                style="""
                    background-color: #F0EFEF;
                    border: 2px solid black;
                    border-radius: 3px;
                    box-shadow: 3px;
                """,
                max_width=800,
            )
        ).add_to(m)

        # Update tooltip with precipitation info
        for feature in self.geojson_data['features']:
            state_name = feature['properties'].get('name')
            precip = state_precip.get(state_name, 0.0)
            intensity = self._get_intensity_label(precip)
            
            # This is a bit hacky as Folium's GeoJsonTooltip doesn't easily support 
            # dynamic content based on external dicts without re-processing the GeoJSON.
            # But we can inject it into the feature properties temporarily.
            feature['properties']['precipitation'] = f"{precip:.2f} mm"
            feature['properties']['intensity'] = intensity

        # Re-create tooltip with the new properties
        geo_json.tooltip = folium.GeoJsonTooltip(
            fields=['name', 'precipitation', 'intensity'],
            aliases=['Negeri:', 'Hujan:', 'Tahap:'],
            localize=True
        )

        # Add Legend
        legend_html = self._create_legend_html(title)
        m.get_root().html.add_child(folium.Element(legend_html))

        return m

    def save_html(self, folium_map: folium.Map, output_path: Optional[Path] = None) -> Path:
        """
        Save the Folium map to an HTML file.

        Args:
            folium_map: The folium.Map object to save.
            output_path: Optional path to save the file. If None, uses default.

        Returns:
            The Path where the file was saved.
        """
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = OUTPUT_DIR / f"radar_{timestamp}.html"

        folium_map.save(str(output_path))
        logger.info(f"Map saved to {output_path}")
        return output_path

    @staticmethod
    def _get_color(precip_mm: float) -> str:
        """Get color based on precipitation levels."""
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
    def _get_intensity_label(precip_mm: float) -> str:
        """Get BM intensity label based on precipitation levels."""
        if precip_mm < 0.1:
            return "Tiada"
        elif precip_mm <= 2.5:
            return "Ringan"
        elif precip_mm <= 10.0:
            return "Sederhana"
        elif precip_mm <= 50.0:
            return "Lebat"
        else:
            return "Sangat Lebat"

    def _create_legend_html(self, title: str) -> str:
        """Create HTML for the map legend."""
        labels = [
            ("Tiada", COLOR_MAP["No Rain"]),
            ("Ringan", COLOR_MAP["Light"]),
            ("Sederhana", COLOR_MAP["Moderate"]),
            ("Lebat", COLOR_MAP["Heavy"]),
            ("Sangat Lebat", COLOR_MAP["Extreme"])
        ]
        
        legend_items = ""
        for label, color in labels:
            legend_items += f"""
                <div>
                    <i style="background: {color}; width: 18px; height: 18px; float: left; margin-right: 8px; opacity: 0.7;"></i>
                    {label}
                </div>
            """

        html = f"""
        <div style="position: fixed; 
                    bottom: 50px; left: 50px; width: 160px; height: 160px; 
                    background-color: white; border:2px solid grey; z-index:9999; font-size:14px;
                    padding: 10px;
                    border-radius: 5px;
                    ">
            <b>{title}</b><br>
            {legend_items}
        </div>
        """
        return html
