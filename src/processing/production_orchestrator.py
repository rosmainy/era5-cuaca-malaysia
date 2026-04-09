"""
Production Orchestrator — FalakTech Layer 7 (Session 83)
Automates Daily Weather Summary synthesis by connecting Layer 1 (ERA5) and Layer 5 (OSINT).

Rules:
- Precipitation > 50mm = High Risk (Lesson #241).
- OSINT Verification = Ground Truth.
- Output: Markdown reports for Dashboard delivery.
"""

import os
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List, Optional

from src.processing.radar_processor import RadarProcessor
from src.processing.geojson_handler import GeoJSONHandler
from src.utils.message_schema import AgentMessage, validate_agent_message
from src.utils.constants import GEOJSON_PATH

logger = logging.getLogger(__name__)

class ProductionOrchestrator:
    """
    Orchestrator for automated production of weather reports.
    Connects raw data insights with verified ground truth.
    """

    def __init__(
        self, 
        geojson_path: Optional[Path] = None,
        osint_dir: str = "data/processed/osint_results",
        output_dir: str = "reports/daily"
    ):
        """Initialize with necessary paths and handlers."""
        self.geojson_path = geojson_path or GEOJSON_PATH
        self.geojson_handler = GeoJSONHandler(self.geojson_path)
        self.processor = RadarProcessor(self.geojson_handler)
        self.osint_dir = Path(osint_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"ProductionOrchestrator initialized.")

    def run_daily_pipeline(self, date_str: str, netcdf_path: Path) -> Dict[str, Any]:
        """
        Run the full production pipeline for a specific date.
        
        Args:
            date_str: Date in YYYY-MM-DD format.
            netcdf_path: Path to the ERA5 NetCDF file for that date.
            
        Returns:
            Dictionary containing the synthesis results.
        """
        logger.info(f"🚀 Running Production Pipeline for {date_str}")
        
        # 1. Get ERA5 Radar Data (Layer 1)
        radar_data = self.processor.get_radar_data(netcdf_path)
        
        # 2. Get OSINT Verification (Layer 5)
        osint_data = self._find_osint_verification(date_str)
        
        # 3. Synthesize Report
        report_content = self._synthesize_report(date_str, radar_data, osint_data)
        
        # 4. Save Report
        report_path = self.output_dir / f"weather_summary_{date_str}.md"
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_content)
            
        logger.info(f"✅ Daily Weather Summary saved to {report_path}")
        
        # 5. Create System Message for Layer 7 (Streamlit)
        summary = {
            "date": date_str,
            "report_path": str(report_path),
            "high_risk_states": [s for s, d in radar_data.items() if d['precip_mm'] > 50],
            "osint_verified": osint_data is not None,
            "timestamp": datetime.now().isoformat()
        }
        
        return summary

    def _find_osint_verification(self, date_str: str) -> Optional[Dict[str, Any]]:
        """Search for OSINT verification files matching the date."""
        # Filename pattern: flood_verification_*_YYYY-MM-DD.json
        pattern = f"*_{date_str}.json"
        logger.info(f"Searching for OSINT files in {self.osint_dir} with pattern {pattern}")
        files = list(self.osint_dir.glob(pattern))
        logger.info(f"Found {len(files)} files: {files}")
        for osint_file in files:
            try:
                with open(osint_file, "r") as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error reading OSINT file {osint_file}: {e}")
        return None

    def _synthesize_report(
        self, 
        date: str, 
        radar_data: Dict[str, Any], 
        osint_data: Optional[Dict[str, Any]]
    ) -> str:
        """Create a Markdown report combining all insights."""
        
        # Determine overall risk
        max_precip = max([d['precip_mm'] for d in radar_data.values()]) if radar_data else 0
        risk_level = "EXTREME" if max_precip > 100 else "HIGH" if max_precip > 50 else "MODERATE"
        
        report = f"""# 🌦️ Daily Weather Summary — {date}
**Status:** {risk_level} RISK | **Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 1. Grid Analysis (ERA5 Layer 1)
Analisis data grid menunjukkan taburan hujan seperti berikut:

| State | Avg Precip (mm) | Intensity | Status |
| :--- | :--- | :--- | :--- |
"""
        for state, data in sorted(radar_data.items(), key=lambda x: x[1]['precip_mm'], reverse=True):
            alert = "🚨" if data['precip_mm'] > 50 else "⚠️" if data['precip_mm'] > 20 else "✅"
            report += f"| {state} | {data['precip_mm']:.2f} | {data['intensity']} | {alert} |\n"

        report += f"""
## 2. OSINT Ground Truth (Layer 5)
"""
        if osint_data:
            report += f"""
✅ **Verified via OSINT:** {osint_data.get('location', 'Unknown Location')}
- **SAR Flood Ratio:** {osint_data.get('sar_data', {}).get('flood_pixel_ratio', 0):.4f}
- **News Count:** {len(osint_data.get('news_ground_truth', []))}
- **Top Evidence:** {osint_data.get('news_ground_truth', [{}])[0].get('url', 'N/A')}

> **Verification Note:** Data radar mengesahkan kehadiran isyarat banjir di lapangan.
"""
        else:
            report += f"""
⚠️ **No OSINT Verification Found**
Sistem belum menerima pengesahan OSINT untuk tarikh ini. Sila jalankan `OSINTOrchestrator` jika anomali curah hujan tinggi dikesan.
"""

        report += f"""
## 3. Executive Insights (Layer 7)
- **Primary Risk:** {max_precip:.2f}mm peak precipitation detected.
- **Action Required:** {"Dispatch ground inspection for high-risk states." if risk_level != "MODERATE" else "Routine monitoring."}
- **B2B Opportunity:** {"Emergency response support needed in heavy rain areas." if max_precip > 50 else "Infrastructure planning."}

---
*FalakTech AI OS — Automated Delivery System*
"""
        return report

if __name__ == "__main__":
    # Test run for Dec 18 and 19, 2021 (Sri Muda Flood)
    logging.basicConfig(level=logging.INFO)
    orchestrator = ProductionOrchestrator()
    
    for test_date in ["2021-12-18", "2021-12-19"]:
        test_file = Path(f"data/raw/era5_precip_{test_date.replace('-', '')}.nc")
        
        if test_file.exists():
            result = orchestrator.run_daily_pipeline(test_date, test_file)
            print(f"Pipeline Result for {test_date}: {json.dumps(result, indent=2)}")
        else:
            print(f"Test file {test_file} not found.")
