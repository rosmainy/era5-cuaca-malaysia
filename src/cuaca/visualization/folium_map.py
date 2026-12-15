import base64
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

    # Keyless Esri basemaps. Default view uses satellite imagery so the
    # transparent radar rain cells and state boundary lines stand out clearly.
    BASEMAPS = [
        (
            "Esri World Imagery (Satelit)",
            "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
            "Tiles &copy; Esri &mdash; Source: Esri, Maxar, Earthstar Geographics, and the GIS User Community",
            True,
        ),
        (
            "Esri World Terrain (Relief)",
            "https://server.arcgisonline.com/ArcGIS/rest/services/World_Terrain_Base/MapServer/tile/{z}/{y}/{x}",
            "Tiles &copy; Esri &mdash; Esri, DeLorme, NAVTEQ",
            False,
        ),
        (
            "Esri Light Gray Canvas",
            "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
            "Tiles &copy; Esri &mdash; Esri, DeLorme, NAVTEQ",
            False,
        ),
    ]

    # Fixed list of major Malaysian cities for map labels: (name, lat, lon)
    CITIES = [
        ("Alor Setar", 6.1184, 100.3660),
        ("George Town", 5.4141, 100.3288),
        ("Ipoh", 4.5975, 101.0901),
        ("Kuala Lumpur", 3.1390, 101.6869),
        ("Seremban", 2.7297, 101.9381),
        ("Melaka", 2.1896, 102.2501),
        ("Kluang", 2.0307, 103.3181),
        ("Johor Bahru", 1.4927, 103.7414),
        ("Kuantan", 3.8077, 103.3260),
        ("Kuala Terengganu", 5.3302, 103.1408),
        ("Kota Bharu", 6.1254, 102.2386),
        ("Kuching", 1.5533, 110.3592),
        ("Sibu", 2.2873, 111.8300),
        ("Miri", 4.3995, 113.9914),
        ("Kota Kinabalu", 5.9804, 116.0735),
        ("Sandakan", 5.8394, 118.1172),
    ]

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

            # Detailed state boundary GeoJSON (all 16 states/federal
            # territories, geoBoundaries ADM1). Kept separate from the coarse
            # ERA5 state polygons so rain aggregation is unchanged.
            self.boundaries_data: Optional[dict] = None
            boundaries_path = Path(geojson_path).with_name(
                "malaysia_states_boundaries.geojson"
            )
            if boundaries_path.exists():
                with open(boundaries_path, 'r', encoding='utf-8') as bf:
                    bdata = json.load(bf)
                self.boundaries_data = self._reduce_precision(
                    copy.deepcopy(bdata), precision=4
                )
                logger.info(
                    "Loaded state boundaries GeoJSON from %s (%d features)",
                    boundaries_path,
                    len(self.boundaries_data.get('features', [])),
                )
            else:
                logger.warning(
                    "State boundaries GeoJSON not found at %s; boundary layer skipped",
                    boundaries_path,
                )

            # District (ADM2) boundary GeoJSON, 159 districts assigned to
            # their state. Drawn under the state lines.
            self.districts_data: Optional[dict] = None
            districts_path = Path(geojson_path).with_name(
                "malaysia_districts_boundaries.geojson"
            )
            if districts_path.exists():
                with open(districts_path, 'r', encoding='utf-8') as df:
                    ddata = json.load(df)
                self.districts_data = self._reduce_precision(
                    copy.deepcopy(ddata), precision=4
                )
                logger.info(
                    "Loaded district boundaries GeoJSON from %s (%d features)",
                    districts_path,
                    len(self.districts_data.get('features', [])),
                )
            else:
                logger.warning(
                    "District boundaries GeoJSON not found at %s; district layer skipped",
                    districts_path,
                )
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
                # Keep only the properties our app uses (name for states,
                # district/state for ADM2 district boundaries).
                props = feature.get("properties", {})
                kept = {
                    k: props[k]
                    for k in ("name", "district", "state", "label_lat", "label_lon")
                    if k in props
                }
                feature["properties"] = kept if kept else {"name": None}
        return data

    def create_precipitation_map(
        self,
        state_precip: Dict[str, float],
        title: str = "Radar Hujan Malaysia",
        image_overlay: Optional[Dict[str, Any]] = None
    ) -> folium.Map:
        """
        Create a full-screen Folium map with the latest MET radar as the main
        layer over the keyless Esri satellite basemap, state boundary
        outlines, city labels and floating glass HUD/cards.

        The ERA5 state rain polygons and the Leaflet layer switcher are not
        emitted (mobile APK view); ``state_precip`` is accepted for API
        compatibility with the CLI pipeline.

        Args:
            state_precip: Dictionary mapping state names to precipitation in mm.
            title: Title for the map legend.
            image_overlay: Optional dict with 'image_path' and 'bounds'.

        Returns:
            A folium.Map object.
        """
        m = folium.Map(
            location=MALAYSIA_CENTER,
            zoom_start=DEFAULT_ZOOM,
            tiles=None,  # Basemaps added below (keyless Esri layers)
            zoom_control=True,
            control_scale=True,
        )

        # Default basemap only (mobile APK view: no layer switcher UI).
        # Other BASEMAPS entries stay defined for optional desktop/CLI use.
        for layer_name, url, attribution, is_default in self.BASEMAPS:
            if not is_default:
                continue
            folium.TileLayer(
                tiles=url,
                attr=attribution,
                name=layer_name,
                max_zoom=16,
                show=True,
                control=False,
            ).add_to(m)

        # Main layer: latest MET radar rain cells, georeferenced as image overlays
        radar_items = self._add_met_radar_overlays(m)

        # The ERA5 state rain polygons and the Leaflet layer-control box are
        # intentionally not emitted in this mobile view: every layer that
        # stays on the map is on by default.

        # District boundaries (ADM2, dashed thin lines) are added first so
        # the brighter state lines are drawn above them.
        self._add_district_boundaries(m)

        # State boundaries (all 16 states + federal territories) as a
        # bright outline overlay, on by default above the radar layer.
        self._add_state_boundaries(m)

        # Add image overlay if provided (e.g., ERA5 TIF or SAR image)
        if image_overlay:
            self._add_image_overlay(m, image_overlay)

        # City labels (no layer switcher)
        self._add_city_labels(m)

        # Bottom accordion cards (radar legend, FalakTech HUD, MET warnings)
        # plus full-screen CSS and JS handlers.
        self._add_hud_and_controls(m, radar_items)

        return m

    # ------------------------------------------------------------------
    # MET radar map overlays (default main layer)
    # ------------------------------------------------------------------
    def _add_met_radar_overlays(self, m: folium.Map) -> List[dict]:
        """Add georeferenced MET radar rain overlays to the map.

        Returns metadata for the HUD (one dict per radar region).
        """
        items: List[dict] = []
        try:
            from ..data_sources.met_radar import fetch_radar_overlays

            overlays = fetch_radar_overlays()
        except Exception as exc:  # noqa: BLE001 - never break map generation
            logger.warning("MET radar overlays unavailable: %s", exc)
            return items

        for item in overlays:
            try:
                encoded = base64.b64encode(Path(item["path"]).read_bytes()).decode()
            except OSError as exc:
                logger.warning("Could not read radar overlay %s: %s", item.get("key"), exc)
                continue
            data_url = f"data:image/png;base64,{encoded}"
            label = str(item.get("label") or item.get("key"))
            ImageOverlay(
                data_url,
                bounds=item["bounds"],  # [[south, west], [north, east]]
                opacity=0.95,
                name=f"Radar MET — {label}",
                interactive=False,
                cross_origin=False,
                zindex=5,
                control=True,
                show=True,
            ).add_to(m)
            items.append(
                {
                    "key": item.get("key"),
                    "label": label,
                    "bounds": item.get("bounds"),
                    "fetched_at": item.get("fetched_at", ""),
                    "http_last_modified": item.get("http_last_modified", ""),
                    "stale": bool(item.get("stale")),
                    "size": (item.get("width"), item.get("height")),
                }
            )
            logger.info(
                "MET radar overlay added: %s bounds=%s size=%sx%s",
                label,
                item.get("bounds"),
                item.get("width"),
                item.get("height"),
            )
        return items

    @staticmethod
    def _format_my_time(http_last_modified: str, fetched_at: str) -> str:
        """Format a radar timestamp in Malaysian time (MYT)."""
        months = ["Jan", "Feb", "Mac", "Apr", "Mei", "Jun", "Jul", "Ogo", "Sep", "Okt", "Nov", "Dis"]
        try:
            from email.utils import parsedate_to_datetime
            from datetime import timedelta, timezone

            if http_last_modified:
                dt = parsedate_to_datetime(http_last_modified)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                my = dt.astimezone(timezone(timedelta(hours=8)))
                return f"{my.day} {months[my.month - 1]} {my.year}, {my.strftime('%H:%M')} MYT"
        except Exception:  # noqa: BLE001
            pass
        if fetched_at:
            return str(fetched_at)[:16].replace("T", " ") + " MYT"
        return "—"

    # ------------------------------------------------------------------
    # State boundaries layer (all 16 states / federal territories)
    # ------------------------------------------------------------------
    def _add_state_boundaries(self, m: folium.Map) -> Optional[folium.GeoJson]:
        """Add the 16-state boundary outline layer (lines only, on by default)."""
        if not self.boundaries_data:
            logger.warning("State boundaries layer skipped: data not available")
            return None

        def boundary_style(feature):
            return {
                "color": "#ffe14d",  # bright yellow, readable over satellite & radar
                "weight": 1.8,
                "opacity": 0.95,
                "fill": False,
                "fillOpacity": 0.0,
            }

        def highlight_style(feature):
            return {
                "color": "#ffffff",
                "weight": 3.0,
                "opacity": 1.0,
                "fill": False,
                "fillOpacity": 0.0,
            }

        layer = folium.GeoJson(
            self.boundaries_data,
            name="Sempadan Negeri",
            show=True,
            control=True,
            style_function=boundary_style,
            highlight_function=highlight_style,
            tooltip=folium.GeoJsonTooltip(
                fields=["name"],
                aliases=["Negeri:"],
                localize=True,
                sticky=True,
                labels=True,
                style=(
                    "background-color: rgba(15,23,42,0.88); color: #f8fafc; "
                    "border: 1px solid rgba(255,255,255,0.35); border-radius: 6px; "
                    "font-size: 12px; padding: 4px 8px;"
                ),
            ),
        )
        layer.add_to(m)
        logger.info(
            "State boundaries layer added: %d features",
            len(self.boundaries_data.get("features", [])),
        )
        return layer

    # ------------------------------------------------------------------
    # District boundaries layer (ADM2, 159 districts)
    # ------------------------------------------------------------------
    def _add_district_boundaries(self, m: folium.Map) -> Optional[folium.GeoJson]:
        """Add ADM2 district boundary outlines (thin dashed light grey).

        Added before the state boundary layer so the yellow state lines stay
        dominant on top.
        """
        if not self.districts_data:
            logger.warning("District boundaries layer skipped: data not available")
            return None

        def district_style(feature):
            return {
                "color": "#e5e7eb",  # light grey/white, quieter than state lines
                "weight": 1.0,
                "opacity": 0.8,
                "dashArray": "4 4",
                "fill": False,
                "fillOpacity": 0.0,
            }

        def highlight_style(feature):
            return {
                "color": "#ffffff",
                "weight": 1.6,
                "opacity": 1.0,
                "dashArray": "4 4",
                "fill": False,
                "fillOpacity": 0.0,
            }

        layer = folium.GeoJson(
            self.districts_data,
            name="Sempadan Daerah",
            show=True,
            control=False,
            style_function=district_style,
            highlight_function=highlight_style,
            tooltip=folium.GeoJsonTooltip(
                fields=["district", "state"],
                aliases=["Daerah:", "Negeri:"],
                localize=True,
                sticky=True,
                labels=True,
                style=(
                    "background-color: rgba(15,23,42,0.88); color: #f8fafc; "
                    "border: 1px solid rgba(255,255,255,0.35); border-radius: 6px; "
                    "font-size: 12px; padding: 4px 8px;"
                ),
            ),
        )
        layer.add_to(m)
        logger.info(
            "District boundaries layer added: %d features",
            len(self.districts_data.get("features", [])),
        )
        return layer

    # ------------------------------------------------------------------
    # Floating UI: glass HUD, opacity slider, Home button, MET card
    # ------------------------------------------------------------------
    def _add_hud_and_controls(self, m: folium.Map, radar_items: List[dict]) -> None:
        import html as html_lib

        map_name = m.get_name()
        center_lat, center_lon = MALAYSIA_CENTER

        # Radar timestamp / source line for the HUD
        meta_parts = []
        for it in radar_items:
            when = self._format_my_time(it.get("http_last_modified", ""), it.get("fetched_at", ""))
            meta_parts.append(
                f"{html_lib.escape(it['label'])}: {html_lib.escape(when)}"
                + (" (cache)" if it.get("stale") else "")
            )
        if meta_parts:
            radar_meta = "Radar MET dikemas kini — " + " · ".join(meta_parts)
        else:
            radar_meta = "Radar MET tidak dapat diambil."

        warnings_html, forecast_html, warning_count = self._build_met_info_html()
        badge = (
            f'<span style="background:#ef4444;color:#fff;border-radius:9px;'
            f'padding:0 6px;font-size:10px;margin-left:6px;">{warning_count} amaran</span>'
            if warning_count
            else '<span style="opacity:.75;font-size:10px;margin-left:6px;">tiada amaran</span>'
        )

        radar_legend_body = self._create_radar_legend_html()

        # District label points (one per ADM2 district) for the zoom-gated
        # JS label layer. Names are HTML-escaped because they go into DivIcon html.
        district_labels = []
        for feat in (self.districts_data or {}).get("features", []):
            props = feat.get("properties", {})
            name = props.get("district")
            lat = props.get("label_lat")
            lon = props.get("label_lon")
            if name and lat is not None and lon is not None:
                district_labels.append(
                    {
                        "name": html_lib.escape(str(name)),
                        "lat": lat,
                        "lon": lon,
                    }
                )
        district_labels_json = json.dumps(district_labels, ensure_ascii=False)
        logger.info("District name labels prepared: %d", len(district_labels))

        # Live radar config: the HTML refreshes the MET radar overlays from
        # met.gov.my when online (CORS is open: Access-Control-Allow-Origin: *),
        # georeferencing the raw image in-browser with the same affine used by
        # met_radar.py. The baked base64 overlays stay as offline fallback.
        radar_live: Dict[str, Any] = {}
        try:
            from ..data_sources.met_radar import (
                BASEMAP_PALETTE,
                RADAR_GEOREF,
                RADAR_SOURCES,
                RAIN_PALETTE,
            )

            for it in radar_items:
                key = it.get("key")
                if key in RADAR_GEOREF and key in RADAR_SOURCES and it.get("bounds"):
                    g = RADAR_GEOREF[key]
                    radar_live[key] = {
                        "label": it.get("label") or key,
                        "url": RADAR_SOURCES[key]["url"],
                        "map_width": g["map_width"],
                        "lon": list(g["lon"]),
                        "lat": list(g["lat"]),
                        "bounds": it.get("bounds"),
                    }
            radar_live_cfg = json.dumps(
                {
                    "radars": radar_live,
                    "rain": [list(c) for c in RAIN_PALETTE],
                    "base": [list(c) for c in BASEMAP_PALETTE],
                    "ppd": 50.0,
                },
                ensure_ascii=False,
            )
        except Exception as exc:  # noqa: BLE001 - live refresh is optional
            logger.warning("Live radar config unavailable: %s", exc)
            radar_live_cfg = json.dumps({"radars": {}})
        logger.info("Live radar config prepared for: %s", ", ".join(sorted(radar_live)) or "none")

        html = f"""
<style>
  html, body {{ height: 100%; width: 100%; margin: 0; padding: 0; overflow: hidden; }}
  #map, .folium-map {{ position: absolute !important; inset: 0; width: 100vw !important; height: 100vh !important; }}
  .leaflet-container {{ font-family: system-ui, 'Segoe UI', Arial, sans-serif; }}
  .glass {{
    background: rgba(15, 23, 42, 0.72);
    color: #f8fafc;
    -webkit-backdrop-filter: blur(10px);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 12px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
  }}
  .leaflet-control-attribution {{ background: rgba(15,23,42,0.55) !important; color: #e2e8f0 !important; font-size: 10px; }}
  .leaflet-control-attribution a {{ color: #7dd3fc !important; }}
  /* Keep vector layers (state + district boundaries) above radar images */
  .leaflet-overlay-pane svg {{ z-index: 450 !important; }}
  .leaflet-overlay-pane svg path {{ filter: drop-shadow(0 0 1.2px rgba(0, 0, 0, 0.95)); }}
  #btn-home {{
    cursor: pointer; font-size: 12px; font-weight: 600; padding: 6px 12px;
    color: #f8fafc; background: rgba(56, 189, 248, 0.25);
    border: 1px solid rgba(255,255,255,0.3); border-radius: 8px;
  }}
  #btn-home:hover {{ background: rgba(56, 189, 248, 0.45); }}
  /* District name labels: subtle white text, shown at zoom >= 8 only */
  .district-label-wrap {{ background: transparent; border: none; }}
  .district-label {{
    font-size: 9px; font-weight: 500; color: #f8fafc;
    text-shadow: 0 0 2px #000, 0 0 3px #000, 0 1px 2px #000;
    white-space: nowrap; transform: translate(-50%, -50%);
    pointer-events: none; opacity: .92; letter-spacing: .1px;
  }}
  #bottom-stack {{
    position: fixed; left: 8px; right: 8px; bottom: 8px; z-index: 1000;
    display: flex; flex-direction: column; gap: 6px;
    max-width: 480px; margin: 0 auto;
    max-height: calc(100vh - 16px); overflow-y: auto;
  }}
  .bottom-card {{ overflow: hidden; flex: 0 0 auto; }}
  .card-toggle {{
    all: unset; display: flex; width: 100%; box-sizing: border-box;
    padding: 10px 12px; cursor: pointer; font-weight: 700; font-size: 12.5px;
    justify-content: space-between; align-items: center; gap: 8px;
  }}
  .card-toggle .caret {{ font-size: 11px; opacity: .85; flex: 0 0 auto; }}
  .card-sub {{ font-weight: 500; opacity: .75; font-size: 10px; margin-left: 4px; }}
  .card-body {{
    display: none; max-height: 34vh; overflow-y: auto;
    padding: 8px 12px 10px; font-size: 12px; line-height: 1.35;
    border-top: 1px solid rgba(255,255,255,0.18);
  }}
  .card-body a {{ color: #7dd3fc; }}
  .met-warning {{ border-left: 3px solid #f59e0b; padding: 4px 6px; margin: 6px 0; background: rgba(245,158,11,0.12); border-radius: 4px; }}
</style>

<div id="bottom-stack">

  <div id="radar-legend-card" class="glass bottom-card">
    <button class="card-toggle" type="button" data-target="radar-legend-body" aria-expanded="false">
      <span>Legenda Radar MET <span class="card-sub">17 aras · mm/j</span></span>
      <span class="caret">▸</span>
    </button>
    <div id="radar-legend-body" class="card-body">
      {radar_legend_body}
    </div>
  </div>

  <div id="hud-card" class="glass bottom-card">
    <button class="card-toggle" type="button" data-target="hud-body" aria-expanded="false">
      <span>FalakTech Cuaca <span class="card-sub">Radar Hujan MET Malaysia</span></span>
      <span class="caret">▸</span>
    </button>
    <div id="hud-body" class="card-body">
      <div style="font-weight:700;font-size:13px;letter-spacing:.2px;">FalakTech Cuaca — Radar Hujan MET Malaysia</div>
      <div id="radar-meta" style="font-size:11px;opacity:.88;margin-top:2px;">{radar_meta}</div>
      <div style="margin-top:8px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:11px;">
        <button id="btn-home" type="button" title="Kembali ke pandangan Malaysia">⌂ Home</button>
      </div>
    </div>
  </div>

  <div id="met-card" class="glass bottom-card">
    <button id="met-toggle" class="card-toggle" type="button" data-target="met-body" aria-expanded="false">
      <span>Amaran &amp; Ramalan MET Terkini <span id="met-badge">{badge}</span></span>
      <span class="caret">▸</span>
    </button>
    <div id="met-body" class="card-body">
      <div style="font-weight:700;font-size:12px;margin:2px 0 4px;">Amaran Cuaca</div>
      <div id="met-warnings">{warnings_html}</div>
      <div style="font-weight:700;font-size:12px;margin:10px 0 4px;">Ramalan Kebangsaan</div>
      <div id="met-forecast">{forecast_html}</div>
      <div id="met-live-note" style="font-size:10px;opacity:.75;margin-top:8px;">Sumber: MET Malaysia (met.gov.my) &amp; api.data.gov.my (CC BY 4.0)</div>
    </div>
  </div>
</div>

<script>
(function () {{
  function init() {{
    var map = window['{map_name}'];
    if (!map || typeof map.eachLayer !== 'function') {{ setTimeout(init, 60); return; }}

    var home = document.getElementById('btn-home');
    if (home) {{
      home.addEventListener('click', function () {{
        map.setView([{center_lat}, {center_lon}], {DEFAULT_ZOOM}, {{ animate: true }});
      }});
    }}

    // District name labels at centroids; only visible at zoom >= 8 so the
    // far-out Malaysia view stays uncluttered. Non-interactive markers so
    // the district GeoJSON hover tooltip keeps working underneath.
    var DISTRICT_MIN_ZOOM = 8;
    var districtData = {district_labels_json};
    var districtLayer = L.layerGroup();
    districtData.forEach(function (d) {{
      var icon = L.divIcon({{
        className: 'district-label-wrap',
        html: '<div class="district-label">' + d.name + '</div>',
        iconSize: [0, 0],
        iconAnchor: [0, 0]
      }});
      L.marker([d.lat, d.lon], {{
        icon: icon, interactive: false, keyboard: false, zIndexOffset: -100
      }}).addTo(districtLayer);
    }});
    function updateDistrictLabels() {{
      var show = map.getZoom() >= DISTRICT_MIN_ZOOM;
      if (show && !map.hasLayer(districtLayer)) {{ districtLayer.addTo(map); }}
      else if (!show && map.hasLayer(districtLayer)) {{ map.removeLayer(districtLayer); }}
    }}
    map.on('zoomend', updateDistrictLabels);
    updateDistrictLabels();

    // Bottom accordion: all three cards start collapsed; one card open at a time.
    var toggles = document.querySelectorAll('.card-toggle');
    toggles.forEach(function (btn) {{
      btn.addEventListener('click', function () {{
        var target = document.getElementById(btn.getAttribute('data-target'));
        if (!target) return;
        var willOpen = target.style.display !== 'block';
        toggles.forEach(function (b) {{
          var tb = document.getElementById(b.getAttribute('data-target'));
          if (tb) tb.style.display = 'none';
          b.setAttribute('aria-expanded', 'false');
          var c = b.querySelector('.caret');
          if (c) c.textContent = '▸';
        }});
        if (willOpen) {{
          target.style.display = 'block';
          btn.setAttribute('aria-expanded', 'true');
          var caret = btn.querySelector('.caret');
          if (caret) caret.textContent = '▾';
        }}
      }});
    }});

    // ---- Live MET radar (online refresh; baked snapshot = offline fallback) ----
    var RADAR_LIVE = {radar_live_cfg};
    var radarMetaEl = document.getElementById('radar-meta');
    var radarSnapshotText = radarMetaEl ? radarMetaEl.textContent : '';
    var radarLayers = [];
    map.eachLayer(function (layer) {{
      if (layer instanceof L.ImageOverlay) radarLayers.push(layer);
    }});
    var radarItems = [];
    (function () {{
      if (!RADAR_LIVE || !RADAR_LIVE.radars) return;
      Object.keys(RADAR_LIVE.radars).forEach(function (key) {{
        var rc = RADAR_LIVE.radars[key];
        var rb = rc.bounds;
        if (!rb) return;
        radarLayers.forEach(function (layer) {{
          if (!layer.getBounds) return;
          var lb = layer.getBounds();
          if (Math.abs(lb.getSouth() - rb[0][0]) < 2e-3 && Math.abs(lb.getWest() - rb[0][1]) < 2e-3 &&
              Math.abs(lb.getNorth() - rb[1][0]) < 2e-3 && Math.abs(lb.getEast() - rb[1][1]) < 2e-3) {{
            radarItems.push({{ key: key, cfg: rc, layer: layer }});
          }}
        }});
      }});
    }})();

    function mytNow() {{
      var d = new Date(Date.now() + 8 * 3600 * 1000);
      var months = ['Jan','Feb','Mac','Apr','Mei','Jun','Jul','Ogo','Sep','Okt','Nov','Dis'];
      function p(n) {{ return (n < 10 ? '0' : '') + n; }}
      return d.getUTCDate() + ' ' + months[d.getUTCMonth()] + ' ' + d.getUTCFullYear() + ' ' +
        p(d.getUTCHours()) + ':' + p(d.getUTCMinutes()) + ' MYT';
    }}

    function blobToImage(blob) {{
      return new Promise(function (resolve, reject) {{
        var u = URL.createObjectURL(blob);
        var im = new Image();
        im.onload = function () {{ URL.revokeObjectURL(u); resolve(im); }};
        im.onerror = function () {{ URL.revokeObjectURL(u); reject(new Error('decode gagal')); }};
        im.src = u;
      }});
    }}

    // Georeference the raw MET composite image in the browser: inverse affine
    // maps each output (lon/lat) pixel to a source pixel, then pixels closer to
    // the rain palette than the baked basemap palette are kept (rest transparent).
    function warpRadarImage(srcImage, rc) {{
      var w = srcImage.naturalWidth || srcImage.width;
      var h = srcImage.naturalHeight || srcImage.height;
      var sc = document.createElement('canvas');
      sc.width = w; sc.height = h;
      var sctx = sc.getContext('2d', {{ willReadFrequently: true }});
      sctx.drawImage(srcImage, 0, 0);
      var sdata = sctx.getImageData(0, 0, w, h).data;
      var mw = Math.min(rc.map_width, w);
      var south = rc.bounds[0][0], west = rc.bounds[0][1], north = rc.bounds[1][0], east = rc.bounds[1][1];
      var dlon = east - west, dlat = north - south;
      var ppd = RADAR_LIVE.ppd || 50;
      var ow = Math.max(1, Math.round(dlon * ppd));
      var oh = Math.max(1, Math.round(dlat * ppd));
      var sx = dlon / ow, sy = dlat / oh;
      var c0 = rc.lon[0], c1 = rc.lon[1], c2 = rc.lon[2];
      var d0 = rc.lat[0], d1 = rc.lat[1], d2 = rc.lat[2];
      var det = c1 * d2 - c2 * d1;
      var mi00 = d2 / det, mi01 = -c2 / det, mi10 = -d1 / det, mi11 = c1 / det;
      var rain = RADAR_LIVE.rain, base = RADAR_LIVE.base;
      var out = document.createElement('canvas');
      out.width = ow; out.height = oh;
      var octx = out.getContext('2d');
      var img = octx.createImageData(ow, oh);
      var od = img.data;
      var r, g, b, dr, db, i, t, dd, x, y, lon, lat, lond, latd, si, oi;
      for (var Y = 0; Y < oh; Y++) {{
        lat = north - (Y + 0.5) * sy;
        latd = lat - d0;
        for (var X = 0; X < ow; X++) {{
          lon = west + (X + 0.5) * sx;
          lond = lon - c0;
          x = Math.round(mi00 * lond + mi01 * latd);
          y = Math.round(mi10 * lond + mi11 * latd);
          if (x < 0 || y < 0 || x >= mw || y >= h) continue;
          si = (y * w + x) * 4;
          r = sdata[si]; g = sdata[si + 1]; b = sdata[si + 2];
          dr = 1e12;
          for (i = 0; i < rain.length; i++) {{
            t = rain[i];
            dd = (r - t[0]) * (r - t[0]) + (g - t[1]) * (g - t[1]) + (b - t[2]) * (b - t[2]);
            if (dd < dr) dr = dd;
          }}
          db = 1e12;
          for (i = 0; i < base.length; i++) {{
            t = base[i];
            dd = (r - t[0]) * (r - t[0]) + (g - t[1]) * (g - t[1]) + (b - t[2]) * (b - t[2]);
            if (dd < db) db = dd;
          }}
          if (dr < db) {{
            oi = (Y * ow + X) * 4;
            od[oi] = r; od[oi + 1] = g; od[oi + 2] = b; od[oi + 3] = 255;
          }}
        }}
      }}
      octx.putImageData(img, 0, 0);
      return out;
    }}

    var radarBusy = false;
    var radarLastAttempt = 0;

    function refreshRadar() {{
      if (radarBusy || !radarItems.length) return;
      radarBusy = true;
      radarLastAttempt = Date.now();
      var okLabels = [], failLabels = [];
      Promise.all(radarItems.map(function (it) {{
        var url = it.cfg.url + (it.cfg.url.indexOf('?') >= 0 ? '&' : '?') + 't=' + Date.now();
        return fetch(url, {{ cache: 'no-store', mode: 'cors' }})
          .then(function (resp) {{
            if (!resp.ok) throw new Error('HTTP ' + resp.status);
            return resp.blob();
          }})
          .then(blobToImage)
          .then(function (im) {{
            var out = warpRadarImage(im, it.cfg);
            it.layer.setUrl(out.toDataURL('image/png'));
            okLabels.push(it.cfg.label);
          }})
          .catch(function () {{ failLabels.push(it.cfg.label); }});
      }})).then(function () {{
        radarBusy = false;
        if (!radarMetaEl) return;
        if (okLabels.length) {{
          radarMetaEl.textContent = 'Radar MET langsung (online) — ' + okLabels.join(' · ') +
            ' dikemas kini ' + mytNow() +
            (failLabels.length ? ' · guna snapshot: ' + failLabels.join(', ') : '');
        }} else {{
          radarMetaEl.textContent = 'Radar MET offline — guna imej snapshot terbakar. ' + radarSnapshotText;
        }}
      }});
    }}
    refreshRadar();
    setInterval(refreshRadar, 15 * 60 * 1000);
    document.addEventListener('visibilitychange', function () {{
      if (!document.hidden && Date.now() - radarLastAttempt > 5 * 60 * 1000) {{
        refreshRadar();
      }}
    }});

    // ---- Live MET warnings + national forecast (api.data.gov.my, CORS *) ----
    var MET_WARN_URL = 'https://api.data.gov.my/weather/warning/?limit=20';
    var MET_FORECAST_URL = 'https://api.data.gov.my/weather/forecast/';
    function escHtml(s) {{
      return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {{
        return {{'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}}[c];
      }});
    }}
    function renderWarnings(rows) {{
      var active = (rows || []).filter(function (w) {{
        var issue = w.warning_issue || {{}};
        var tb = issue.title_bm || '', te = issue.title_en || '';
        return (tb || te) && tb.toLowerCase() !== 'tiada nasihat';
      }});
      var whtml = '';
      if (!active.length) {{
        whtml = '<div style="font-size:12px;opacity:.8;">Tiada amaran aktif.</div>';
      }}
      active.forEach(function (w) {{
        var issue = w.warning_issue || {{}};
        var title = escHtml(issue.title_bm || issue.title_en || 'Amaran');
        var valid = escHtml((w.valid_from || '—') + ' → ' + (w.valid_to || '—'));
        var text = String(w.text_bm || w.text_en || '');
        if (text.length > 320) text = text.slice(0, 320).replace(/\s+$/, '') + '…';
        whtml += '<div class="met-warning"><div style="font-weight:700;font-size:12px;">' + title + '</div>' +
          '<div style="font-size:10px;opacity:.75;">Sah: ' + valid + '</div>' +
          '<div style="font-size:11px;margin-top:2px;">' + escHtml(text) + '</div></div>';
      }});
      var wEl = document.getElementById('met-warnings');
      if (wEl) wEl.innerHTML = whtml;
      var bEl = document.getElementById('met-badge');
      if (bEl) {{
        bEl.innerHTML = active.length
          ? '<span style="background:#ef4444;color:#fff;border-radius:9px;padding:0 6px;font-size:10px;margin-left:6px;">' + active.length + ' amaran</span>'
          : '<span style="opacity:.75;font-size:10px;margin-left:6px;">tiada amaran</span>';
      }}
    }}
    function renderForecast(rows) {{
      if (!rows || !rows.length) return false;
      var counts = {{}}, order = [], total = 0;
      rows.forEach(function (r) {{
        var k = String(r.summary_forecast || '').trim();
        if (!k) return;
        total++;
        if (!counts[k]) {{ counts[k] = 0; order.push(k); }}
        counts[k]++;
      }});
      order.sort(function (a, b) {{ return counts[b] - counts[a]; }});
      var items = order.slice(0, 4).map(function (k) {{
        return '<li style="margin:1px 0;">' + escHtml(k) + ' — ' + counts[k] + ' lokasi</li>';
      }}).join('');
      var fEl = document.getElementById('met-forecast');
      if (fEl) {{
        fEl.innerHTML = '<div style="font-size:11px;opacity:.9;">Ringkasan kebangsaan ' +
          escHtml(rows[0].date || '') + ' (' + total + ' lokasi):</div>' +
          '<ul style="margin:4px 0 0 16px;padding:0;font-size:11px;">' + items + '</ul>';
      }}
      return true;
    }}
    function mytDate(offsetDays) {{
      var d = new Date(Date.now() + 8 * 3600 * 1000 - (offsetDays || 0) * 86400000);
      function p(n) {{ return (n < 10 ? '0' : '') + n; }}
      return d.getUTCFullYear() + '-' + p(d.getUTCMonth() + 1) + '-' + p(d.getUTCDate());
    }}
    var metBusy = false;
    var metNoteBase = 'Sumber: MET Malaysia (met.gov.my) & api.data.gov.my (CC BY 4.0)';
    function refreshMetInfo() {{
      if (metBusy) return;
      metBusy = true;
      var warnP = fetch(MET_WARN_URL, {{ cache: 'no-store', mode: 'cors' }})
        .then(function (r) {{ if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }})
        .then(function (rows) {{ renderWarnings(rows); return true; }})
        .catch(function () {{ return false; }});
      var fcP = fetch(MET_FORECAST_URL + '?filter=' + mytDate(0) + '@date', {{ cache: 'no-store', mode: 'cors' }})
        .then(function (r) {{ if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }})
        .then(function (rows) {{
          if (rows && rows.length) return rows;
          return fetch(MET_FORECAST_URL + '?filter=' + mytDate(1) + '@date', {{ cache: 'no-store', mode: 'cors' }})
            .then(function (r2) {{ return r2.ok ? r2.json() : []; }});
        }})
        .then(function (rows) {{ return renderForecast(rows); }})
        .catch(function () {{ return false; }});
      Promise.all([warnP, fcP]).then(function (res) {{
        metBusy = false;
        var note = document.getElementById('met-live-note');
        if (!note) return;
        var stamp = mytNow();
        if (res[0] && res[1]) {{
          note.textContent = metNoteBase + ' · dikemas kini langsung ' + stamp;
        }} else if (res[0] || res[1]) {{
          note.textContent = metNoteBase + ' · sebahagian langsung ' + stamp + ', sebahagian snapshot';
        }} else {{
          note.textContent = metNoteBase + ' · offline — guna snapshot terbakar';
        }}
      }});
    }}
    refreshMetInfo();
    setInterval(refreshMetInfo, 15 * 60 * 1000);
    document.addEventListener('visibilitychange', function () {{
      if (!document.hidden) refreshMetInfo();
    }});
  }}
  if (document.readyState === 'loading') {{
    document.addEventListener('DOMContentLoaded', init);
  }} else {{
    init();
  }}
}})();
</script>
"""
        m.get_root().html.add_child(folium.Element(html))


    def _build_met_info_html(self) -> Tuple[str, str, int]:
        """Build HTML fragments for MET warnings and national forecast.

        Returns (warnings_html, forecast_html, active_warning_count).
        """
        import html as html_lib

        # --- Warnings / forecast -------------------------------------------
        warnings = []
        warnings_error = ""
        forecast_rows = []
        forecast_error = ""
        try:
            from ..data_sources.met_malaysia import ForecastCache, get_warnings

            cache_warn = ForecastCache(Path("cache/met_forecast"))
            try:
                warnings = get_warnings(cache_warn, refresh=True)
            except Exception as refresh_exc:  # noqa: BLE001 - fall back to cache
                logger.warning("MET warnings refresh failed (%s); using cache", refresh_exc)
                warnings = get_warnings(cache_warn)
        except Exception as exc:  # noqa: BLE001
            logger.warning("MET warnings fetch failed: %s", exc)
            warnings_error = str(exc)

        try:
            from ..data_sources.met_malaysia import (
                FORECAST_URL,
                ForecastCache,
                fetch_json,
            )

            cache_fc = ForecastCache(Path("cache/met_forecast"))
            try:
                forecast_rows, _stale = fetch_json(cache_fc, FORECAST_URL, ttl=6 * 3600, refresh=True)
            except Exception as refresh_exc:  # noqa: BLE001 - fall back to cache
                logger.warning("MET forecast refresh failed (%s); using cache", refresh_exc)
                forecast_rows, _stale = fetch_json(cache_fc, FORECAST_URL, ttl=6 * 3600)
        except Exception as exc:  # noqa: BLE001
            logger.warning("MET forecast fetch failed: %s", exc)
            forecast_error = str(exc)

        warnings_html = ""
        active = []
        if warnings_error:
            warnings_html = '<div style="color:#fca5a5;font-size:12px;">Amaran MET tidak dapat diambil.</div>'
        else:
            active = [
                w for w in warnings
                if (w.title_bm or w.title_en)
                and (w.title_bm or "").lower() != "tiada nasihat"
            ]
            if not active:
                warnings_html = '<div style="font-size:12px;opacity:.8;">Tiada amaran aktif.</div>'
            for w in active:
                title = html_lib.escape(w.title_bm or w.title_en or "Amaran")
                valid = html_lib.escape(f"{w.valid_from or '—'} → {w.valid_to or '—'}")
                text = html_lib.escape(w.text_bm or w.text_en or "")
                if len(text) > 320:
                    text = text[:320].rstrip() + "…"
                warnings_html += f"""
                <div class="met-warning">
                  <div style="font-weight:700;font-size:12px;">{title}</div>
                  <div style="font-size:10px;opacity:.75;">Sah: {valid}</div>
                  <div style="font-size:11px;margin-top:2px;">{text}</div>
                </div>"""

        forecast_html = ""
        if forecast_error:
            forecast_html = '<div style="color:#fca5a5;font-size:12px;">Ramalan MET tidak dapat diambil.</div>'
        elif forecast_rows:
            from collections import Counter

            dates = sorted({str(r.get("date", "")) for r in forecast_rows if r.get("date")})
            if dates:
                target_date = dates[0]
                rows = [r for r in forecast_rows if str(r.get("date", "")) == target_date]
                counts = Counter(
                    str(r.get("summary_forecast") or "").strip()
                    for r in rows
                    if str(r.get("summary_forecast") or "").strip()
                )
                total = len(rows)
                top = counts.most_common(4)
                items = "".join(
                    f'<li style="margin:1px 0;">{html_lib.escape(k)} — {v} lokasi</li>'
                    for k, v in top
                )
                forecast_html = (
                    f'<div style="font-size:11px;opacity:.9;">Ringkasan kebangsaan '
                    f'{html_lib.escape(target_date)} ({total} lokasi):</div>'
                    f'<ul style="margin:4px 0 0 16px;padding:0;font-size:11px;">{items}</ul>'
                )

        return warnings_html, forecast_html, len(active)

    # ------------------------------------------------------------------
    # Cities / image overlay / legend (existing helpers)
    # ------------------------------------------------------------------
    def _add_city_labels(self, m: folium.Map) -> None:
        """Add small dot+label markers for major Malaysian cities."""
        group = folium.FeatureGroup(name="Label Bandar", show=True, control=False)
        for name, lat, lon in self.CITIES:
            html = (
                '<div style="font-size:12px;font-weight:600;color:#fff;'
                'text-shadow:0 0 3px #000,0 0 4px #000,0 1px 2px #000;'
                'white-space:nowrap;transform:translate(4px,-6px);">'
                '<span style="display:inline-block;width:7px;height:7px;'
                'border-radius:50%;background:#38bdf8;border:1.5px solid #fff;'
                'box-shadow:0 0 3px rgba(0,0,0,.9);margin-right:3px;'
                'vertical-align:middle;"></span>'
                f"{name}</div>"
            )
            folium.Marker(
                location=[lat, lon],
                icon=folium.DivIcon(html=html, icon_size=(0, 0), icon_anchor=(0, 0)),
                tooltip=name,
            ).add_to(group)
        group.add_to(m)

    def _add_image_overlay(self, m: folium.Map, overlay_data: Dict[str, Any]) -> None:
        """Add an image overlay to the map."""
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
        """Create HTML for the floating glass legend (ERA5 colour scale)."""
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
                <div style="display:flex;align-items:center;margin:2px 0;">
                    <i style="background: {color}; width: 14px; height: 14px; margin-right: 6px; opacity: 0.85; border-radius: 2px; display:inline-block;"></i>
                    {label}
                </div>
            """

        html = f"""
        <div id="era5-legend" class="glass" style="position: fixed;
                    bottom: 14px; left: 12px; width: 148px;
                    z-index: 999; font-size: 11px; padding: 8px 10px;
                    line-height: 1.3;">
            <b>Hujan ERA5 (negeri)</b>
            <div style="font-size:10px;opacity:.8;margin:2px 0 4px;">Skala hujan mm/hari — hanya lapisan ERA5 (togol, lalai tutup)</div>
            {legend_items}
            <div style="font-size:9px;opacity:.7;margin-top:5px;border-top:1px solid rgba(255,255,255,.18);padding-top:4px;">Sempadan: geoBoundaries / OSM (ODbL)</div>
        </div>
        """
        return html

    def _create_radar_legend_html(self) -> str:
        """Create the radar MET colour scale card from the real MET legend.

        Thresholds and RGB swatches come from RADAR_LEGEND, which was
        extracted pixel-by-pixel from the legend baked into the MET
        composite radar images (CAPPI dBZ panel, mm/h values).
        """
        from ..data_sources.met_radar import RADAR_LEGEND

        rows = ""
        n = len(RADAR_LEGEND)
        for idx, (label, rgb) in enumerate(RADAR_LEGEND):
            hex_color = "#%02x%02x%02x" % rgb
            # Top band is ">400.0", lower bands are thresholds (>= value).
            prefix = ">" if idx == 0 else "≥ "
            rows += (
                f'<div style="display:flex;align-items:center;gap:6px;height:15px;">'
                f'<i style="display:inline-block;width:26px;height:11px;'
                f'background:{hex_color};border-radius:2px;'
                f'border:1px solid rgba(255,255,255,.25);"></i>'
                f'<span style="font-variant-numeric:tabular-nums;">{prefix}{label}</span>'
                f'</div>'
            )

        return f"""
        <div style="font-size:10px;opacity:.85;margin-bottom:5px;">Kadar hujan CAPPI (mm/j) — {n} aras, dari tertinggi (magenta) ke terendah (biru)</div>
        <div style="display:grid;grid-auto-flow:column;grid-template-rows:repeat(9,16px);grid-template-columns:1fr 1fr;gap:2px 10px;font-size:10.5px;">
            {rows}
        </div>
        <div style="font-size:9px;opacity:.7;margin-top:6px;border-top:1px solid rgba(255,255,255,.18);padding-top:4px;">Sumber: legenda terbakar MET Malaysia (radar komposit)</div>
        """
