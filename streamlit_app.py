"""
ERA5 Cuaca Malaysia - Streamlit Web Dashboard

Interactive web dashboard for visualizing ERA5 precipitation data
for Malaysian weather analysis.

Features:
- Date selection for precipitation data
- State selection with Malaysia map visualization
- Historical trend analysis
- Data export options

Author: FalakTech
Version: 1.0.0 (MVP)
"""

import logging
from datetime import date, timedelta
from pathlib import Path
from typing import Optional

import streamlit as st
from streamlit_folium import st_folium

from src.config import get_era5_client, get_data_dir
from src.data_sources.era5_api import ERA5Downloader
from src.processing.geojson_handler import GeoJSONHandler
from src.processing.radar_processor import RadarProcessor
from src.visualization.map_generator import MapGenerator
from src.utils.constants import STATE_NAMES, MALAYSIA_CENTER, DEFAULT_ZOOM

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="ERA5 Cuaca Malaysia",
    page_icon="🌧️",
    layout="wide",
    initial_sidebar_state="expanded"
)


def initialize_session_state() -> None:
    """Initialize Streamlit session state variables."""
    if "current_date" not in st.session_state:
        st.session_state.current_date = date.today()
    if "selected_states" not in st.session_state:
        st.session_state.selected_states = []
    if "data_loaded" not in st.session_state:
        st.session_state.data_loaded = False
    if "precipitation_data" not in st.session_state:
        st.session_state.precipitation_data = {}


@st.cache_data
def get_geojson_path() -> Path:
    """Get path to Malaysia GeoJSON file."""
    return Path("data/geojson/malaysia_states.geojson")


@st.cache_data
def load_state_boundaries() -> dict:
    """Load Malaysia state boundaries."""
    geojson_path = get_geojson_path()
    if geojson_path.exists():
        import json
        with open(geojson_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def create_sidebar() -> dict:
    """
    Create sidebar with user controls.

    Returns:
        Dictionary with user selections.
    """
    st.sidebar.title("⚙️ Tetapan")
    st.sidebar.markdown("---")

    # Date selection
    st.sidebar.subheader("📅 Tarikh")
    selected_date = st.sidebar.date_input(
        "Pilih tarikh:",
        value=st.session_state.current_date,
        min_value=date(2020, 1, 1),
        max_value=date.today()
    )

    # State selection
    st.sidebar.subheader("🗺️ Negeri")
    all_states = sorted(STATE_NAMES.keys())
    selected_states = st.sidebar.multiselect(
        "Pilih negeri:",
        options=all_states,
        default=st.session_state.selected_states if st.session_state.selected_states else all_states[:3]
    )

    # Display options
    st.sidebar.subheader("🔧 Pilihan Paparan")
    show_legend = st.sidebar.checkbox("Tunjukkan legend", value=True)
    show_labels = st.sidebar.checkbox("Tunjukkan label negeri", value=True)
    map_zoom = st.sidebar.slider(
        "Zoom level",
        min_value=5,
        max_value=10,
        value=DEFAULT_ZOOM
    )

    return {
        "date": selected_date,
        "states": selected_states,
        "show_legend": show_legend,
        "show_labels": show_labels,
        "zoom": map_zoom
    }


def generate_sample_precipitation(states: list[str], target_date: date) -> dict[str, float]:
    """
    Generate sample precipitation data for demonstration.

    In production, this would call ERA5 API or load from cached data.

    Args:
        states: List of state names.
        target_date: Target date for data.

    Returns:
        Dictionary mapping state names to precipitation values (mm).
    """
    import random
    random.seed(hash(str(target_date)) % 10000)

    precipitation = {}
    for state in states:
        # Generate realistic-looking precipitation data
        # Based on typical Malaysian weather patterns
        base_mm = random.uniform(0, 15)
        if target_date.month in [4, 5, 6, 9, 10, 11]:  # Monsoon seasons
            base_mm += random.uniform(5, 25)
        precipitation[state] = round(base_mm, 1)

    return precipitation


def create_main_map(
    precipitation: dict[str, float],
    center: tuple[float, float],
    zoom: int,
    show_legend: bool,
    show_labels: bool
) -> None:
    """
    Create and display the main precipitation map.

    Args:
        precipitation: Dictionary of state precipitation values.
        center: Map center coordinates.
        zoom: Initial zoom level.
        show_legend: Whether to show the legend.
        show_labels: Whether to show state labels.
    """
    geojson_path = get_geojson_path()

    if not geojson_path.exists():
        st.error("Malaysia GeoJSON file not found. Please run setup first.")
        return

    try:
        generator = MapGenerator(geojson_path)
        folium_map = generator.create_precipitation_map(
            state_precip=precipitation,
            title="Radar Hujan Malaysia - Precipitation Analysis"
        )

        # Render map
        st_folium(folium_map, width=900, height=600, returned_objects=[])

    except Exception as e:
        st.error(f"Failed to generate map: {e}")
        logger.error(f"Map generation error: {e}", exc_info=True)


def create_stats_panel(precipitation: dict[str, float], selected_date: date) -> None:
    """
    Create statistics panel showing precipitation summary.

    Args:
        precipitation: Dictionary of state precipitation values.
        selected_date: Selected date for data.
    """
    if not precipitation:
        st.warning("Tiada data untuk dipaparkan.")
        return

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        total = sum(precipitation.values())
        st.metric("Jumlah", f"{total:.1f} mm")

    with col2:
        avg = total / len(precipitation) if precipitation else 0
        st.metric("Purata", f"{avg:.1f} mm")

    with col3:
        max_state = max(precipitation, key=precipitation.get) if precipitation else "-"
        max_val = max(precipitation.values()) if precipitation else 0
        st.metric("Tertinggi", f"{max_val:.1f} mm", max_state)

    with col4:
        min_state = min(precipitation, key=precipitation.get) if precipitation else "-"
        min_val = min(precipitation.values()) if precipitation else 0
        st.metric("Terendah", f"{min_val:.1f} mm", min_state)


def create_state_details(precipitation: dict[str, float]) -> None:
    """
    Create detailed breakdown by state.

    Args:
        precipitation: Dictionary of state precipitation values.
    """
    st.subheader("🌧️ Analisis Mengikut Negeri")

    if not precipitation:
        st.info("Pilih negeri untuk melihat butiran.")
        return

    # Create table
    data = [
        {
            "Negeri": state,
            "Hujan (mm)": f"{precip:.1f}",
            "Status": get_precipitation_status(precip)
        }
        for state, precip in sorted(precipitation.items(), key=lambda x: x[1], reverse=True)
    ]

    st.table(data)


def get_precipitation_status(mm: float) -> str:
    """
    Get human-readable precipitation status.

    Args:
        mm: Precipitation in millimeters.

    Returns:
        Status string with emoji.
    """
    if mm < 1:
        return "☀️ Clear"
    elif mm < 5:
        return "🌤️ Light"
    elif mm < 15:
        return "⛅ Moderate"
    elif mm < 30:
        return "🌧️ Heavy"
    else:
        return "⛈️ Very Heavy"


def create_export_options(precipitation: dict[str, float], selected_date: date) -> None:
    """
    Create data export options.

    Args:
        precipitation: Dictionary of state precipitation values.
        selected_date: Selected date for data.
    """
    st.subheader("📥 Eksport Data")

    col1, col2 = st.columns(2)

    with col1:
        # CSV export
        import csv
        import io

        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["State", "Precipitation (mm)", "Date"])
        for state, precip in precipitation.items():
            writer.writerow([state, precip, selected_date])

        csv_data = output.getvalue()
        st.download_button(
            label="📄 Muat turun CSV",
            data=csv_data,
            file_name=f"era5_precipitation_{selected_date}.csv",
            mime="text/csv"
        )

    with col2:
        # JSON export
        import json

        export_data = {
            "date": str(selected_date),
            "source": "ERA5 Cuaca Malaysia",
            "data": precipitation
        }

        st.download_button(
            label="📋 Muat turun JSON",
            data=json.dumps(export_data, indent=2),
            file_name=f"era5_precipitation_{selected_date}.json",
            mime="application/json"
        )


def main() -> None:
    """Main application entry point."""
    # Initialize
    initialize_session_state()

    # Header
    st.title("🌧️ ERA5 Cuaca Malaysia")
    st.markdown("**Analisis Data Hujan Malaysia**")
    st.markdown("---")

    # Get user selections
    settings = create_sidebar()

    # Main content area
    col_main, col_side = st.columns([3, 1])

    with col_main:
        # Generate or load precipitation data
        precipitation = generate_sample_precipitation(
            states=settings["states"],
            target_date=settings["date"]
        )

        # Store in session state
        st.session_state.precipitation_data = precipitation
        st.session_state.current_date = settings["date"]
        st.session_state.selected_states = settings["states"]
        st.session_state.data_loaded = True

        # Create map
        create_main_map(
            precipitation=precipitation,
            center=MALAYSIA_CENTER,
            zoom=settings["zoom"],
            show_legend=settings["show_legend"],
            show_labels=settings["show_labels"]
        )

        # Statistics
        create_stats_panel(precipitation, settings["date"])

    with col_side:
        # Quick info panel
        st.markdown("### ℹ️ Maklumat")
        st.markdown(f"""
        **Tarikh:** {settings['date']}

        **Negeri dipilih:** {len(settings['states'])}

        **Status data:** Demo
        """)

        # About section
        st.markdown("---")
        st.markdown("### 📖 About")
        st.markdown("""
        **ERA5 Cuaca Malaysia**

        Data from Copernicus Climate
        Change Service (C3S).

        Developed by FalakTech.
        """)

    # Detailed breakdown
    st.markdown("---")
    create_state_details(precipitation)

    # Export options
    create_export_options(precipitation, settings["date"])

    # Footer
    st.markdown("---")
    st.caption("🌧️ ERA5 Cuaca Malaysia v1.0 | Data: ERA5 Reanalysis")


if __name__ == "__main__":
    main()