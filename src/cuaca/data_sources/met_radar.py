"""Fetch MET Malaysia public composite radar images with a short local cache.

The images are published at https://www.met.gov.my/data/radar_*.gif without
any API key.  Despite the .gif suffix the current payloads are PNG files, so
the MIME type is detected from the magic bytes.  A 15-minute TTL is used;
when a refresh fails the last cached copy is kept and marked stale.
"""
from __future__ import annotations

import json
import logging
import time
from pathlib import Path
from typing import Any, Optional

import requests

LOGGER = logging.getLogger(__name__)

USER_AGENT = "FalakTechCuaca/1.0 (+https://falaktech.my)"
DEFAULT_CACHE_DIR = Path("cache/met_radar")
DEFAULT_TTL_SECONDS = 15 * 60
REQUEST_TIMEOUT = 15

RADAR_SOURCES: dict[str, dict[str, str]] = {
    "peninsular": {
        "label": "Semenanjung Malaysia",
        "url": "https://www.met.gov.my/data/radar_peninsular.gif",
    },
    "east": {
        "label": "Sabah & Sarawak",
        "url": "https://www.met.gov.my/data/radar_east.gif",
    },
}


def _detect_mime(data: bytes) -> Optional[str]:
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return "image/gif"
    if data[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    return None


def _meta_path(cache_dir: Path, key: str) -> Path:
    return cache_dir / f"radar_{key}.json"


def _image_path(cache_dir: Path, key: str) -> Path:
    return cache_dir / f"radar_{key}.img"


def fetch_radar_images(
    cache_dir: Path | str = DEFAULT_CACHE_DIR,
    ttl_seconds: float = DEFAULT_TTL_SECONDS,
    session: Optional[requests.Session] = None,
) -> list[dict[str, Any]]:
    """Return metadata + local path for each cached MET radar image.

    Each item: {key, label, url, path, mime, bytes, fetched_at, stale}.
    Never raises for network problems; unavailable images are skipped.
    """
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    http = session or requests.Session()
    results: list[dict[str, Any]] = []

    for key, source in RADAR_SOURCES.items():
        img_path = _image_path(cache_dir, key)
        meta_path = _meta_path(cache_dir, key)
        meta: dict[str, Any] = {}
        if meta_path.exists():
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                meta = {}

        fresh = (
            img_path.exists()
            and (time.time() - img_path.stat().st_mtime) <= ttl_seconds
        )

        if not fresh:
            try:
                response = http.get(
                    source["url"],
                    headers={"User-Agent": USER_AGENT, "Cache-Control": "no-cache"},
                    timeout=REQUEST_TIMEOUT,
                )
                response.raise_for_status()
                content = response.content
                mime = _detect_mime(content)
                if not mime:
                    raise ValueError("Response is not a recognised image")
                img_path.write_bytes(content)
                meta = {
                    "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                    "source_url": source["url"],
                    "mime": mime,
                    "bytes": len(content),
                    "http_last_modified": response.headers.get("Last-Modified", ""),
                }
                meta_path.write_text(
                    json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
                )
                LOGGER.info("MET radar updated: %s (%d bytes)", key, len(content))
            except Exception as exc:  # noqa: BLE001 - panel must never break map
                if img_path.exists():
                    LOGGER.warning(
                        "MET radar refresh failed for %s (%s); using cached copy",
                        key,
                        exc,
                    )
                else:
                    LOGGER.warning("MET radar unavailable for %s: %s", key, exc)
                    continue

        data = img_path.read_bytes()
        mime = meta.get("mime") or _detect_mime(data) or "image/png"
        results.append(
            {
                "key": key,
                "label": source["label"],
                "url": source["url"],
                "path": img_path,
                "mime": mime,
                "bytes": len(data),
                "fetched_at": meta.get("fetched_at", ""),
                "http_last_modified": meta.get("http_last_modified", ""),
                "stale": not fresh,
            }
        )

    return results


# ---------------------------------------------------------------------------
# Georeferencing of the MET radar images
# ---------------------------------------------------------------------------
# The MET composite images carry their own baked basemap and a legend panel on
# the right.  Each image was calibrated on 2026-12-15 by matching the state
# border lines printed on its basemap against Malaysia's state boundaries
# (peninsular) and against coastal landmarks (east).  The affine equations map
# a source-image pixel (x, y) inside the map area to geography:
#
#     lon = c0 + c1*x + c2*y
#     lat = d0 + d1*x + d2*y
#
# Residuals are ~3-4 px on the source image (roughly 6-8 km), good enough for
# a national-scale radar overlay.  The east image is an Albers Equal Area
# projection; the affine is a local approximation.
RADAR_GEOREF: dict[str, dict[str, Any]] = {
    "peninsular": {
        "map_width": 568,  # legend panel starts at x=570
        "lon": (96.8515, 1.724912e-02, -8.741634e-04),
        "lat": (9.4322, -8.822194e-04, -1.687697e-02),
    },
    "east": {
        "map_width": 828,  # legend panel starts at x=830
        "lon": (107.1146, 1.684062e-02, -2.007807e-04),
        "lat": (9.3289, -2.001618e-04, -1.678871e-02),
    },
}

# Rain-rate palette sampled from the legend swatches (Rainbow CAPPI dBZ).
RAIN_PALETTE: list[tuple[int, int, int]] = [
    (210, 10, 210),
    (255, 55, 255),
    (255, 115, 255),
    (180, 0, 0),
    (220, 0, 0),
    (255, 38, 0),
    (247, 119, 0),
    (247, 165, 0),
    (255, 209, 0),
    (255, 255, 0),
    (0, 240, 0),
    (0, 200, 0),
    (0, 172, 0),
    (0, 135, 0),
    (52, 206, 236),
    (5, 155, 255),
    (0, 113, 226),
]

# Rain-rate scale read directly from the legends baked into the MET radar
# images (radar_peninsular.gif and radar_east.gif, 15-Dec-2026 22:40 snapshot).
# Both panels are headed "CAPPI (dBZ)" and list 17 rainfall thresholds in
# mm/h next to colour swatches; the colours below are the exact RGB values
# sampled from the centre of each swatch (top = highest rate).  Labels keep
# the MET wording in BM units (mm/j = mm per hour).
RADAR_LEGEND: list[tuple[str, tuple[int, int, int]]] = [
    (">400.0", (210, 10, 210)),
    ("300.0", (255, 55, 255)),
    ("200.0", (255, 115, 255)),
    ("100.0", (180, 0, 0)),
    ("80.0", (220, 0, 0)),
    ("50.0", (255, 38, 0)),
    ("20.0", (247, 119, 0)),
    ("10.0", (247, 165, 0)),
    ("8.0", (255, 209, 0)),
    ("5.0", (255, 255, 0)),
    ("2.0", (0, 240, 0)),
    ("1.0", (0, 200, 0)),
    ("0.8", (0, 172, 0)),
    ("0.5", (0, 135, 0)),
    ("0.2", (52, 206, 236)),
    ("0.1", (5, 155, 255)),
    ("0.05", (0, 113, 226)),
]

# Basemap fill/line colours baked into the MET image (land tan, border brown,
# sea purple, lighter sea, border grey, legend/watermark neutrals).
BASEMAP_PALETTE: list[tuple[int, int, int]] = [
    (207, 152, 88),
    (172, 130, 96),
    (112, 115, 192),
    (100, 103, 175),
    (111, 111, 111),
    (239, 235, 231),
    (243, 243, 243),
    (255, 255, 255),
    (0, 0, 0),  # black fill outside source image after affine warp
]


def _georef_corners(key: str, height: int) -> dict[str, float]:
    georef = RADAR_GEOREF[key]
    c0, c1, c2 = georef["lon"]
    d0, d1, d2 = georef["lat"]
    width = georef["map_width"]
    lons = [c0 + c1 * x + c2 * y for x, y in ((0, 0), (width, 0), (0, height), (width, height))]
    lats = [d0 + d1 * x + d2 * y for x, y in ((0, 0), (width, 0), (0, height), (width, height))]
    return {
        "lon_min": min(lons),
        "lon_max": max(lons),
        "lat_min": min(lats),
        "lat_max": max(lats),
    }


def _hide_basemap(warped) -> "Image.Image":
    """Make MET basemap pixels transparent, keeping only rain colours."""
    try:
        import numpy as np
        from PIL import Image
    except Exception:  # pragma: no cover - optional deps
        return warped

    arr = np.asarray(warped.convert("RGB")).astype(np.int32)
    rain = np.array(RAIN_PALETTE, dtype=np.int32)
    base = np.array(BASEMAP_PALETTE, dtype=np.int32)
    d_rain = ((arr[:, :, None, :] - rain[None, None, :, :]) ** 2).sum(-1).min(-1)
    d_base = ((arr[:, :, None, :] - base[None, None, :, :]) ** 2).sum(-1).min(-1)
    alpha = np.where(d_rain < d_base, 255, 0).astype(np.uint8)
    rgba = np.dstack([arr.astype(np.uint8), alpha])
    return Image.fromarray(rgba, "RGBA")


def georeference_radar_overlay(
    key: str,
    image_path: Path | str,
    out_path: Path | str | None = None,
    pixels_per_degree: float = 50.0,
    hide_basemap: bool = True,
) -> dict[str, Any]:
    """Warp the radar map area of a MET image to a north-up PNG overlay.

    The image is rotated/resampled into an equirectangular (lon/lat) grid so
    that Leaflet's axis-aligned ``imageOverlay`` bounds line up exactly.  When
    ``hide_basemap`` is True the baked tan/purple basemap is made transparent
    so only the coloured rain cells sit on top of the Esri basemap.

    Returns dict: path, bounds ([[south, west], [north, east]]), width, height.
    """
    from PIL import Image

    georef = RADAR_GEOREF[key]
    src = Image.open(image_path).convert("RGB")
    height = src.height
    map_width = int(georef["map_width"])
    src = src.crop((0, 0, min(map_width, src.width), height))

    corners = _georef_corners(key, height)
    lon_min, lon_max = corners["lon_min"], corners["lon_max"]
    lat_min, lat_max = corners["lat_min"], corners["lat_max"]
    dlon = lon_max - lon_min
    dlat = lat_max - lat_min

    out_w = max(1, int(round(dlon * pixels_per_degree)))
    out_h = max(1, int(round(dlat * pixels_per_degree)))
    sx = dlon / out_w
    sy = dlat / out_h

    # Forward mapping (lon, lat) -> source pixel (x, y) is the inverse of the
    # calibrated affine; compute it once here.
    c0, c1, c2 = georef["lon"]
    d0, d1, d2 = georef["lat"]
    det = c1 * d2 - c2 * d1
    if abs(det) < 1e-12:
        raise ValueError(f"Singular georeference for radar image: {key}")
    # x = Mi00*(lon-c0) + Mi01*(lat-d0)
    # y = Mi10*(lon-c0) + Mi11*(lat-d0)
    mi00, mi01 = d2 / det, -c2 / det
    mi10, mi11 = -d1 / det, c1 / det

    # Output pixel (X, Y) -> lon = lon_min + (X+0.5)*sx ; lat = lat_max - (Y+0.5)*sy
    ax = mi00 * sx
    bx = -mi01 * sy
    cx = mi00 * (lon_min - c0 + 0.5 * sx) + mi01 * (lat_max - d0 - 0.5 * sy)
    ay = mi10 * sx
    by = -mi11 * sy
    cy = mi10 * (lon_min - c0 + 0.5 * sx) + mi11 * (lat_max - d0 - 0.5 * sy)

    warped = src.transform(
        (out_w, out_h),
        Image.AFFINE,
        (ax, bx, cx, ay, by, cy),
        resample=Image.BILINEAR,
    )

    if out_path is None:
        out_path = Path(image_path).with_name(f"radar_{key}_overlay.png")
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if hide_basemap:
        result = _hide_basemap(warped)
        result.save(out_path, format="PNG", optimize=True)
    else:
        warped.save(out_path, format="PNG", optimize=True)

    return {
        "path": out_path,
        "bounds": [[round(lat_min, 4), round(lon_min, 4)], [round(lat_max, 4), round(lon_max, 4)]],
        "width": out_w,
        "height": out_h,
        "source_map_width": map_width,
    }


def fetch_radar_overlays(
    cache_dir: Path | str = DEFAULT_CACHE_DIR,
    ttl_seconds: float = DEFAULT_TTL_SECONDS,
    session: Optional[requests.Session] = None,
) -> list[dict[str, Any]]:
    """Fetch cached MET radar images and georeference them as map overlays.

    Each item extends the ``fetch_radar_images`` fields with ``path`` (the
    georeferenced RGBA PNG) and ``bounds`` for Leaflet.  Items whose
    georeferencing fails are skipped.
    """
    overlays: list[dict[str, Any]] = []
    for item in fetch_radar_images(cache_dir, ttl_seconds, session):
        try:
            overlay = georeference_radar_overlay(item["key"], item["path"])
        except Exception as exc:  # noqa: BLE001 - one broken image must not kill map
            LOGGER.warning("MET radar georeference failed for %s: %s", item["key"], exc)
            continue
        merged = dict(item)
        merged.update(overlay)
        merged["path"] = overlay["path"]
        overlays.append(merged)
    return overlays