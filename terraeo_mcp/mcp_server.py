"""Official Model Context Protocol (MCP) stdio server for TerraEO Earth Intelligence."""

from __future__ import annotations

import json
from typing import Any, List

from mcp.server.fastmcp import FastMCP

from terraeo_mcp.client import TerraEOClient

mcp = FastMCP(
    name="terraeo",
    website_url="https://terraeo.com",
    instructions=(
        "TerraEO provides live civilian Earth-observation and physical risk tools with zero API key needed "
        "for starter evaluations: (1) EU EUDR Regulation 2023/1115 zero-deforestation verification using live "
        "Copernicus Sentinel-1 C-Band SAR (cloud-penetrating radar) + ESA WorldCover 2020 (10m) and automated "
        "EU TRACES NT GeoJSON topology repair; (2) Coupled 3D terrain wildfire spread & optimal fuel-break "
        "containment planning (benchmarked up to 83.5% Sorensen-Dice against US NIFC perimeters); "
        "(3) Live ECMWF/GFS offshore wind vessel Go/No-Go weather windows & 72h solar/wind power ramp forecasts; "
        "(4) 1.0m True 4-Band (RGB+NIR) Sentinel-2 super-resolution."
    ),
)


def _dump(payload: Any) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False)


@mcp.tool()
def verify_eudr_deforestation(
    geojson_str: str,
    commodity: str = "wood",
    country_iso: str = "IDN",
    plot_ref: str = "MCP-PLOT-01",
) -> str:
    """
    Run a live EU EUDR (Regulation 2023/1115) zero-deforestation satellite audit and EU TRACES NT
    GeoJSON topology auto-repair on a farm/forestry boundary.

    Args:
        geojson_str: JSON string (or local .geojson file path) of a Polygon, MultiPolygon, or Point (<4 ha).
        commodity: One of wood, rubber, coffee, cocoa, palm_oil, soy, cattle.
        country_iso: ISO-3166 alpha-3 producer country code (e.g. IDN, BRA, CIV, DEU, VNM, MYS).
        plot_ref: Supplier lot or parcel reference ID.
    Returns:
        JSON containing repaired EU TRACES NT geometry, area_ha, ESA WorldCover 2020 10m forest baseline,
        live Copernicus Sentinel-1 RTC C-Band SAR backscatter, risk score, and immutable SHA-256 receipt.
    """
    with TerraEOClient() as client:
        return _dump(
            client.verify_eudr(
                geojson=geojson_str,
                commodity=commodity,
                country_iso=country_iso,
                plot_ref=plot_ref,
            )
        )


@mcp.tool()
def repair_eu_traces_geojson(
    geojson_str: str,
    commodity: str = "wood",
    country_iso: str = "BRA",
    plot_ref: str = "TRACES-PREFLIGHT",
) -> str:
    """
    Validate and auto-repair a malformed supplier GeoJSON file against EU TRACES NT schema rules
    (ring closure, duplicate vertices, WGS-84 bounds, 6-decimal precision, >=4 ha polygon rule,
    and self-intersection detection) and return an upload-ready RFC-7946 FeatureCollection.
    """
    with TerraEOClient() as client:
        audit = client.verify_eudr(
            geojson=geojson_str,
            commodity=commodity,
            country_iso=country_iso,
            plot_ref=plot_ref,
        )
        fc = {
            "traces_nt_ready": (audit.get("assessment") or {}).get("traces_nt_ready"),
            "geometry_audit": audit.get("geometry_audit"),
            "traces_feature_collection": {
                "type": "FeatureCollection",
                "features": [
                    {
                        "type": "Feature",
                        "properties": {
                            "ProducerCountry": audit.get("country_iso") or country_iso,
                            "ProductionPlace": plot_ref,
                            "Commodity": commodity,
                            "AreaHa": (audit.get("geometry_audit") or {}).get("area_ha"),
                            "TerraEOCheckId": audit.get("check_id"),
                            "ProvenanceSHA256": (audit.get("provenance") or {}).get("sha256"),
                        },
                        "geometry": (audit.get("geometry_audit") or {}).get("repaired_geometry"),
                    }
                ],
            },
        }
        return _dump(fc)


@mcp.tool()
def optimize_3d_wildfire_firebreak(
    lat: float,
    lon: float,
    asset_type: str = "utility_solar",
    wind_speed_ms: float = 13.5,
    wind_dir_deg: float = 235.0,
    fuel_moisture_pct: float = 8.0,
    slope_deg: float = 12.0,
    firebreak_budget_km: float = 3.0,
) -> str:
    """
    Compute 72h anisotropic slope-wind wildfire spread exposure and discover optimal GPS fuel-break
    containment corridor geometry around a solar farm, substation, timberland, or WUI facility.
    Returns burned-area reduction %, estimated insurance mitigation credit, and GeoJSON layers.
    """
    with TerraEOClient() as client:
        return _dump(
            client.optimize_firebreak(
                lat=lat,
                lon=lon,
                asset_type=asset_type,
                wind_speed_ms=wind_speed_ms,
                wind_dir_deg=wind_dir_deg,
                fuel_moisture_pct=fuel_moisture_pct,
                slope_deg=slope_deg,
                firebreak_budget_km=firebreak_budget_km,
            )
        )


@mcp.tool()
def list_verified_wildfire_cases() -> str:
    """
    List held-out historical US NIFC / WFIGS satellite wildfire verification cases benchmarked
    against TerraEO's coupled 30m DEM physics solver (up to 83.5% Sorensen-Dice perimeter match).
    """
    with TerraEOClient() as client:
        return _dump(client.list_fire_cases())


@mcp.tool()
def replay_verified_wildfire(case_id: str = "wfigs-1cf9f8f2-53e") -> str:
    """
    Fetch full quantitative benchmark verification metrics (Sorensen-Dice overlap, modeled vs
    observed hectares, peak fireline intensity kW/m, and wind vectors) for a held-out US wildfire case.
    """
    with TerraEOClient() as client:
        return _dump(client.replay_fire_case(case_id))


@mcp.tool()
def forecast_offshore_metocean_windows(
    lat: float = 54.85,
    lon: float = 3.12,
    vessel_profile: str = "ctv_offshore_wind",
    horizon_hours: int = 72,
) -> str:
    """
    Query live ECMWF WAM marine + IFS/GFS atmospheric ensemble forecasts to identify continuous 4h+
    safe Go/No-Go offshore operations windows and standby charter savings.

    Args:
        lat: Offshore lease or buoy latitude (e.g. 54.85 for North Sea Dogger Bank).
        lon: Offshore lease or buoy longitude (e.g. 3.12).
        vessel_profile: ctv_offshore_wind (Hs<=1.5m), jackup_barge (Hs<=1.2m), workboat (Hs<=1.8m), or cable_lay (Hs<=2.2m).
        horizon_hours: Forecast horizon between 24 and 168 hours.
    """
    with TerraEOClient() as client:
        res = client.metocean_windows(lat=lat, lon=lon, vessel_profile=vessel_profile, horizon_hours=horizon_hours)
        res.pop("hourly_72h", None)
        return _dump(res)


@mcp.tool()
def forecast_renewables_72h_ramp(
    lat: float = 31.92,
    lon: float = -102.35,
    asset_type: str = "solar_pv",
    capacity_mw: float = 100.0,
    horizon_hours: int = 72,
) -> str:
    """
    Compute live 72h ECMWF/GFS P10-P90 hourly power generation curves (shortwave GHI solar irradiance
    or 100m hub-height IEC wind power curve) and flag severe wholesale grid ramp events.

    Args:
        lat: Power plant latitude.
        lon: Power plant longitude.
        asset_type: solar_pv or wind_farm.
        capacity_mw: Nameplate capacity in MW.
        horizon_hours: Forecast horizon in hours (24-168).
    """
    with TerraEOClient() as client:
        res = client.energy_forecast(
            lat=lat,
            lon=lon,
            asset_type=asset_type,
            capacity_mw=capacity_mw,
            horizon_hours=horizon_hours,
        )
        res.pop("hourly_72h", None)
        return _dump(res)


@mcp.tool()
def mint_free_sandbox_api_key(email: str, organization: str = "") -> str:
    """
    Mint a free instant TerraEO evaluation API key (5 EUDR plot checks, 5 wildfire runs,
    10 km2 of 1.0m 4-Band Sentinel-2 super-resolution) with no credit card required.
    """
    with TerraEOClient() as client:
        return _dump(client.create_trial_key(email=email, organization=organization))


@mcp.tool()
def submit_1m_super_resolution_job(
    bbox: List[float],
    task: str = "sr_1m_4band",
    include_sar_osm_priors: bool = True,
) -> str:
    """
    Submit a 10m -> 1.0m four-band (RGB+NIR) Sentinel-2 radiometric super-resolution, SAM-3 change
    detection, or SAR-guided cloud removal job (requires TERRAEO_API_KEY env var).

    Args:
        bbox: [min_lon, min_lat, max_lon, max_lat] in WGS-84.
        task: sr_1m_4band, sam3_change, or cloud_removal.
        include_sar_osm_priors: Enable Sentinel-1 SAR + OpenStreetMap structure-tensor constraints.
    """
    with TerraEOClient() as client:
        return _dump(client.create_sr_job(bbox=bbox, task=task, include_sar_osm_priors=include_sar_osm_priors))


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
