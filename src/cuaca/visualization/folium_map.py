import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional, Any, List, Tuple

import folium
from folium.raster_layers import ImageOverlay
from ..constants import (
    MALAYSIA_CENTER,
    DEFAULT_ZOOM,
    OUTPUT_DIR,
    MALAYSIA_BBOX
)
from ..processing.precipitation import RadarProcessor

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
                data = json.load(f)

            # Optimization: Precision reduction for coordinates
            # Level 4 is usually enough for web maps (~11m accuracy)
            import copy
            self.geojson_data = self._reduce_precision(copy.deepcopy(data), precision=4)
            logger.info(f"Loaded GeoJSON data from {geojson_path} (precision reduced to 4)")
        except Exception as e:
            logger.error(f"Failed to load GeoJSON data: {e}")
            raise

    @staticmethod
    def _reduce_precision(data: dict, precision: int = 4) -> dict:
        """Recursively reduce coordinate precision in GeoJSON."""
        def _round_coords(coords):
            if isinstance(coords, (int, float)):
                return round(float(coords), precision)
            elif isinstance(coords, list):
                return [_round_coords(c) for c in coords]
            return coords

        if "features" in data:
            for feature in data["features"]:
                if "geometry" in feature and "coordinates" in feature["geometry"]:
                    feature["geometry"]["coordinates"] = _round_coords(
                        feature["geometry"]["coordinates"]
                    )
                # Remove unnecessary properties to save memory/space
                # Keep only name for our app
                name = feature["properties"].get("name")
                feature["properties"] = {"name": name}
        return data

    def create_precipitation_map(
        self,
        state_precip: Dict[str, float],
        title: str = "Radar Hujan Malaysia",
        image_overlay: Optional[Dict[str, Any]] = None
    ) -> folium.Map:
        """
        Create a Folium map showing precipitation by state.

        Args:
            state_precip: Dictionary mapping state names to precipitation in mm.
            title: Title for the map.
            image_overlay: Optional dict with 'image_path' and 'bounds'.

        Returns:
            A folium.Map object.
        """
        import copy
        geojson_to_use = copy.deepcopy(self.geojson_data)

        for feature in geojson_to_use['features']:
            state_name = feature['properties'].get('name')
            precip = state_precip.get(state_name, 0.0)
            feature['properties']['precipitation'] = f"{precip:.2f} mm"
            feature['properties']['intensity'] = self._get_intensity_label(precip)

        m = folium.Map(
            location=MALAYSIA_CENTER,
            zoom_start=DEFAULT_ZOOM,
            tiles=None  # CARTO needs a key; OSM refuses file:// pages (no Referer)
        )

        def style_function(feature):
            state_name = feature['properties'].get('name')
            precip = state_precip.get(state_name, 0.0)
            return {
                'fillColor': RadarProcessor.get_color(precip),
                'color': 'black',
                'weight': 1,
                'fillOpacity': 0.7
            }

        # Add GeoJSON layer
        folium.GeoJson(
            geojson_to_use,
            style_function=style_function,
            tooltip=folium.GeoJsonTooltip(
                fields=['name', 'precipitation', 'intensity'],
                aliases=['Negeri:', 'Hujan:', 'Tahap:'],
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

        # Add image overlay if provided (e.g., ERA5 TIF or SAR image)
        if image_overlay:
            self._add_image_overlay(m, image_overlay)

        # Add Legend
        legend_html = self._create_legend_html(title)
        m.get_root().html.add_child(folium.Element(legend_html))

        return m

    def _add_image_overlay(self, m: folium.Map, overlay_data: Dict[str, Any]) -> None:
        """Add an image overlay to the map."""
        import base64
        image_path = Path(overlay_data.get('image_path'))
        bounds = overlay_data.get('bounds') # [[lat_min, lon_min], [lat_max, lon_max]]
        name = overlay_data.get('name', 'Satellite/ERA5 Overlay')
        opacity = overlay_data.get('opacity', 0.6)

        if not image_path.exists():
            logger.warning(f"Overlay image not found: {image_path}")
            return

        try:
            # If it's a TIF, we might need to convert it to PNG for display
            # For now, assume we have a way to get a displayable image
            # If it ends with .tif, we use a placeholder or log warning if not handled
            display_path = image_path
            if image_path.suffix.lower() in ['.tif', '.tiff']:
                # Basic conversion to PNG for display if needed
                # (Actual implementation would use rasterio/PIL)
                logger.info(f"Converting TIFF {image_path.name} to displayable format...")
                display_path = self._convert_tif_to_png(image_path)

            with open(display_path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode()

            data_url = f"data:image/png;base64,{encoded}"

            ImageOverlay(
                data_url,
                bounds=bounds,
                origin='upper',
                opacity=opacity,
                name=name,
                interactive=True,
                cross_origin=False,
                zindex=1
            ).add_to(m)

            logger.info(f"Added image overlay: {name} from {display_path.name}")

        except Exception as e:
            logger.error(f"Failed to add image overlay: {e}")

    def _convert_tif_to_png(self, tif_path: Path) -> Path:
        """Simple TIFF to PNG conversion for visualization."""
        import rasterio
        import numpy as np
        from PIL import Image

        png_path = tif_path.with_suffix('.png')
        if png_path.exists():
            return png_path

        try:
            with rasterio.open(tif_path) as src:
                data = src.read(1)
                # Normalize data for visualization (0-255)
                if data.max() > data.min():
                    data_norm = ((data - data.min()) / (data.max() - data.min()) * 255).astype(np.uint8)
                else:
                    data_norm = np.zeros(data.shape, dtype=np.uint8)

                img = Image.fromarray(data_norm)
                img.save(png_path)
                return png_path
        except Exception as e:
            logger.error(f"TIFF conversion failed: {e}")
            return tif_path # Fallback (will likely fail in Folium if not PNG)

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
    def _get_intensity_label(precip_mm: float) -> str:
        """Get BM intensity label based on precipitation levels (Daily Scale)."""
        if precip_mm < 1.0:
            return "Tiada"
        elif precip_mm < 10.0:
            return "Ringan"
        elif precip_mm < 30.0:
            return "Sederhana"
        elif precip_mm < 60.0:
            return "Lebat"
        else:
            return "Sangat Lebat"

    def _create_legend_html(self, title: str) -> str:
        """Create HTML for the map legend."""
        from ..constants import COLOR_MAP
        labels = [
            ("Tiada", COLOR_MAP["No Rain"]),
            ("Ringan", COLOR_MAP["Light"]),
            ("Sederhana", COLOR_MAP["Moderate"]),
            ("Lebat", COLOR_MAP["Heavy"]),
            ("Sangat Lebat", COLOR_MAP["Very Heavy"])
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
