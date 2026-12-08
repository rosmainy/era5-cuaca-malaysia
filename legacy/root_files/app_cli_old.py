#!/usr/bin/env python3
"""
ERA5 Cuaca Malaysia - Main CLI Application

Orchestrates the complete pipeline: download ERA5 data → process → visualize.
"""

import argparse
import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Optional

from src.data_sources.era5_api import ERA5Downloader
from src.processing.geojson_handler import GeoJSONHandler
from src.processing.radar_processor import RadarProcessor
from src.utils.constants import GEOJSON_PATH, OUTPUT_DIR
from src.utils.logger import setup_logging
from src.visualization.map_generator import MapGenerator
from src.visualization.static_exporter import StaticExporter


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    """
    Parse command-line arguments.

    Args:
        argv: Optional list of arguments (for testing). Defaults to sys.argv[1:].

    Returns:
        Parsed arguments namespace.
    """
    parser = argparse.ArgumentParser(
        description="ERA5 Cuaca Malaysia - Radar precipitation pipeline"
    )
    parser.add_argument(
        '--date',
        type=str,
        required=True,
        help='Date for data download in YYYY-MM-DD format'
    )
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=OUTPUT_DIR,
        help=f'Output directory for generated files (default: {OUTPUT_DIR})'
    )
    parser.add_argument(
        '--format',
        choices=['html', 'png', 'both'],
        default='both',
        help='Output format: html, png, or both (default: both)'
    )
    parser.add_argument(
        '--states',
        type=str,
        nargs='*',
        help='Filter specific states (default: all states)'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable DEBUG logging'
    )

    return parser.parse_args(argv)


def run_pipeline(args: argparse.Namespace) -> int:
    """
    Execute the complete ERA5 → processing → visualization pipeline.

    Args:
        args: Parsed command-line arguments.

    Returns:
        0 for success, 1 for failure.
    """
    logger = logging.getLogger(__name__)
    generated_files = []

    try:
        # 1. Setup logging
        from src.utils.logger import setup_logging
        setup_logging(verbose=args.verbose)
        logger.info("=" * 60)
        logger.info("ERA5 Cuaca Malaysia Pipeline Started")
        logger.info("=" * 60)

        # 2. Validate date
        try:
            target_date = datetime.strptime(args.date, "%Y-%m-%d").date()
        except ValueError:
            logger.error(f"Invalid date format: {args.date}. Use YYYY-MM-DD")
            return 1

        logger.info(f"Target date: {target_date}")
        logger.info(f"Output directory: {args.output_dir}")

        # Ensure output directory exists
        args.output_dir.mkdir(parents=True, exist_ok=True)

        # 3. Download ERA5 data
        logger.info("Step 1/5: Downloading ERA5 data...")
        downloader = ERA5Downloader(output_dir=Path("data/raw"))
        netcdf_path = downloader.download(target_date)
        logger.info(f"Downloaded: {netcdf_path}")

        # 4. Load GeoJSON boundaries first (RadarProcessor needs it)
        logger.info("Step 2/5: Loading GeoJSON boundaries...")
        geo_handler = GeoJSONHandler()
        available_states = geo_handler.get_state_names()
        logger.info(f"GeoJSON loaded: {len(available_states)} states")

        # 5. Process radar data
        logger.info("Step 3/5: Processing radar data...")
        processor = RadarProcessor(geo_handler)
        dataset = processor.load_era5_data(netcdf_path)
        state_data = processor.aggregate_by_state(dataset)
        logger.info(f"Processed data for {len(state_data)} states")

        # 5. Filter states if requested
        if args.states:
            filtered = {s: state_data[s] for s in args.states if s in state_data}
            missing = [s for s in args.states if s not in state_data]
            if missing:
                logger.warning(f"States not found: {missing}")
            state_data = filtered
            logger.info(f"Filtered to {len(state_data)} states")

        # 6. Generate HTML map if requested
        if args.format in ('html', 'both'):
            logger.info("Step 4/5: Generating HTML map...")
            map_gen = MapGenerator(GEOJSON_PATH)
            folium_map = map_gen.create_precipitation_map(state_data)
            html_filename = f"radar_hujan_{target_date.strftime('%Y%m%d')}.html"
            html_path = args.output_dir / html_filename
            map_gen.save_html(folium_map, output_path=html_path)
            logger.info(f"HTML map saved: {html_path}")
            generated_files.append(html_path)

        # 8. Generate PNG export if requested
        if args.format in ('png', 'both'):
            logger.info("Step 5/5: Generating PNG map...")
            exporter = StaticExporter(output_dir=args.output_dir)
            png_path = exporter.export_png(
                state_data=state_data,
                timestamp=datetime.combine(target_date, datetime.now().time()),
                title=f"Radar Hujan Malaysia - {target_date.strftime('%d %B %Y')}"
            )
            logger.info(f"PNG map saved: {png_path}")
            generated_files.append(png_path)

        # 9. Summary
        logger.info("=" * 60)
        logger.info("Pipeline completed successfully")
        logger.info(f"Generated {len(generated_files)} file(s):")
        for path in generated_files:
            logger.info(f"  - {path}")
        logger.info("=" * 60)

        return 0

    except KeyboardInterrupt:
        logger.warning("Pipeline interrupted by user")
        return 130
    except Exception as e:
        logger.exception(f"Pipeline failed: {e}")
        logger.error("Pipeline failed. Check logs for details.")
        return 1


def main() -> int:
    """
    Main entry point: parse args, run pipeline, exit with status code.

    Returns:
        Exit status code (0 = success, non-zero = error)
    """
    args = parse_args()
    return run_pipeline(args)


if __name__ == "__main__":
    sys.exit(main())