"""
Sentinel-ERA5 Triple-Hybrid Fusion Model.
Combines ERA5, Sentinel-1 SAR, and OSINT Data for Flood Detection.
Version: 1.0.0-frozen (Sesi 63)
"""

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)

@dataclass
class FloodAnalysisResult:
    """Dataclass for fusion-based flood analysis."""
    state_name: str
    risk_level: str  # LOW, MODERATE, HIGH, CRITICAL
    confidence_score: float
    evidence: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

class FloodFusionModel:
    """
    Orchestrates fusion of multiple data sources to determine flood risk.
    Implements the "Triple-Hybrid Fusion" logic (Lesson #256).
    """

    def __init__(self, version: str = "1.0.0-frozen"):
        self.version = version
        logger.info(f"FloodFusionModel {self.version} initialized")

    def analyze_risk(
        self, 
        era5_data: Dict[str, Any], 
        sar_data: Optional[Dict[str, Any]] = None, 
        osint_data: Optional[Dict[str, Any]] = None
    ) -> FloodAnalysisResult:
        """
        Analyze flood risk for a specific state using triple-hybrid fusion.
        
        Args:
            era5_data: State-level precipitation from RadarProcessor
            sar_data: Satellite flood ratio data
            osint_data: Ground truth news/social signals
            
        Returns:
            FloodAnalysisResult with risk level and evidence
        """
        state_name = era5_data.get("state_name", "Unknown")
        precip_mm = era5_data.get("precip_mm", 0.0)
        
        risk_level = "LOW"
        confidence = 0.5
        evidence = []
        
        # 1. ERA5 Trigger (Meteorological Context)
        if precip_mm > 100:
            risk_level = "MODERATE"
            evidence.append(f"Extreme Rainfall Detected: {precip_mm}mm/day")
            confidence = 0.7
        elif precip_mm > 60:
            risk_level = "LOW" # Still moderate rain but low flood risk without evidence
            evidence.append(f"Heavy Rainfall: {precip_mm}mm/day")
            confidence = 0.6

        # 2. SAR Evidence (Physical Detection)
        sar_val = sar_data.get("flood_ratio", 0.0) if sar_data else 0.0
        if sar_val > 0.1:
            risk_level = "CRITICAL" if risk_level == "MODERATE" else "HIGH"
            evidence.append(f"SAR Flood Detection Confirmed: {sar_val*100:.1f}% ratio")
            confidence = 0.9
        elif sar_val > 0.05:
            risk_level = "HIGH" if risk_level == "MODERATE" else "MODERATE"
            evidence.append(f"SAR Flood Signals Detected: {sar_val*100:.1f}% ratio")
            confidence = 0.8

        # 3. OSINT Override (Ground Truth / Urban Blind Spot)
        osint_signal = osint_data.get("signal", 0) if osint_data else 0
        osint_conf = osint_data.get("confidence", 0.0) if osint_data else 0.0
        
        if osint_signal == 1:
            if risk_level in ["LOW", "MODERATE"]:
                # OSINT Override for Urban Blind Spot (Lesson #256)
                risk_level = "HIGH"
                evidence.append(f"OSINT Override: Flood verified by Ground Truth (Conf: {osint_conf:.2f})")
                confidence = max(confidence, osint_conf)
            elif risk_level == "HIGH":
                risk_level = "CRITICAL"
                evidence.append(f"OSINT Confirmation: Risk elevated to CRITICAL")
                confidence = 0.95
            elif risk_level == "CRITICAL":
                evidence.append(f"OSINT Multi-Confirmation: Triple-verified ground truth")
                confidence = 0.98

        # Metadata Fingerprinting
        metadata = {
            "fusion_version": self.version,
            "timestamp": datetime.now().isoformat(),
            "sources": {
                "era5": True,
                "sar": sar_data is not None,
                "osint": osint_data is not None
            }
        }

        return FloodAnalysisResult(
            state_name=state_name,
            risk_level=risk_level,
            confidence_score=round(confidence, 2),
            evidence=evidence,
            metadata=metadata
        )

    def batch_process(
        self, 
        radar_results: Dict[str, Dict[str, Any]], 
        sar_batch: Dict[str, Any], 
        osint_batch: Dict[str, Any]
    ) -> Dict[str, Dict[str, Any]]:
        """Process all states in a single batch."""
        final_results = {}
        for state, era5 in radar_results.items():
            sar = sar_batch.get(state)
            osint = osint_batch.get(state)
            
            analysis = self.analyze_risk(era5, sar, osint)
            # Convert dataclass to dict for JSON compatibility
            import dataclasses
            final_results[state] = dataclasses.asdict(analysis)
            
        return final_results
