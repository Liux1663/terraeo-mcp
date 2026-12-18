"""HTTP client for the live TerraEO Earth Intelligence & Compliance REST API."""

from __future__ import annotations

import json
import os
import pathlib
from typing import Any, Dict, List, Optional, Union

import httpx


class TerraEOError(RuntimeError):
    """Raised when the TerraEO API returns a non-2xx HTTP status."""


class TerraEOClient:
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = 45.0,
    ) -> None:
        self.api_key = (api_key or os.environ.get("TERRAEO_API_KEY") or "").strip()
        self.base_url = (base_url or os.environ.get("TERRAEO_BASE_URL") or "https://terraeo.com").rstrip("/")
        self.timeout = timeout
        self._http = httpx.Client(timeout=self.timeout)

    def __enter__(self) -> "TerraEOClient":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self._http.close()

    def close(self) -> None:
        self._http.close()

    def _headers(self, require_auth: bool = False) -> Dict[str, str]:
        headers = {
            "Accept": "application/json",
            "User-Agent": "terraeo-mcp/0.1.0",
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        elif require_auth:
            raise TerraEOError(
                "TERRAEO_API_KEY is required for this endpoint. Mint a free instant sandbox key via "
                "mint_free_sandbox_api_key(email=...) or at https://terraeo.com/workspace"
            )
        return headers

    def _request(
        self,
        method: str,
        path: str,
        *,
        json_body: Optional[Dict[str, Any]] = None,
        require_auth: bool = False,
    ) -> Dict[str, Any]:
        url = f"{self.base_url}{path}"
        resp = self._http.request(method, url, json=json_body, headers=self._headers(require_auth))
        if resp.status_code >= 400:
            try:
                detail = resp.json().get("detail", resp.text)
            except Exception:
                detail = resp.text
            raise TerraEOError(f"HTTP {resp.status_code}: {detail}")
        return resp.json()

    def health(self) -> Dict[str, Any]:
        return self._request("GET", "/v1/health")

    def create_trial_key(self, email: str, organization: str = "") -> Dict[str, Any]:
        data = self._request("POST", "/v1/keys/trial", json_body={"email": email, "organization": organization})
        if data.get("api_key"):
            self.api_key = data["api_key"]
        return data

    def verify_eudr(
        self,
        geojson: Union[Dict[str, Any], str, pathlib.Path],
        commodity: str = "wood",
        country_iso: str = "IDN",
        plot_ref: str = "",
        include_1m_sr_evidence: bool = True,
    ) -> Dict[str, Any]:
        if isinstance(geojson, pathlib.Path):
            geojson = json.loads(geojson.read_text(encoding="utf-8"))
        elif isinstance(geojson, str):
            s = geojson.strip()
            if s.startswith("{"):
                geojson = json.loads(s)
            else:
                geojson = json.loads(pathlib.Path(s).read_text(encoding="utf-8"))
        return self._request(
            "POST",
            "/v1/eudr/verify",
            json_body={
                "geojson": geojson,
                "commodity": commodity,
                "country_iso": country_iso,
                "plot_ref": plot_ref,
                "include_1m_sr_evidence": include_1m_sr_evidence,
            },
        )

    def list_fire_cases(self) -> Dict[str, Any]:
        return self._request("GET", "/v1/fire/cases")

    def replay_fire_case(self, case_id: str) -> Dict[str, Any]:
        data = self._request("POST", f"/v1/fire/replay/{case_id}", json_body={})
        # Strip heavy base64 raster texture / DEM grid for clean LLM context consumption
        data.pop("arrival_texture_data_url", None)
        data.pop("dem_grid", None)
        return data

    def optimize_firebreak(
        self,
        lat: float,
        lon: float,
        asset_type: str = "utility_solar",
        wind_speed_ms: float = 12.0,
        wind_dir_deg: float = 235.0,
        fuel_moisture_pct: float = 8.0,
        slope_deg: float = 12.0,
        firebreak_budget_km: float = 3.0,
        horizon_hours: int = 72,
    ) -> Dict[str, Any]:
        return self._request(
            "POST",
            "/v1/fire/optimize",
            json_body={
                "lat": lat,
                "lon": lon,
                "asset_type": asset_type,
                "wind_speed_ms": wind_speed_ms,
                "wind_dir_deg": wind_dir_deg,
                "fuel_moisture_pct": fuel_moisture_pct,
                "slope_deg": slope_deg,
                "firebreak_budget_km": firebreak_budget_km,
                "horizon_hours": horizon_hours,
            },
        )

    def metocean_windows(
        self,
        lat: float,
        lon: float,
        vessel_profile: str = "ctv_offshore_wind",
        horizon_hours: int = 72,
    ) -> Dict[str, Any]:
        return self._request(
            "POST",
            "/v1/metocean/windows",
            json_body={"lat": lat, "lon": lon, "vessel_profile": vessel_profile, "horizon_hours": horizon_hours},
        )

    def energy_forecast(
        self,
        lat: float,
        lon: float,
        asset_type: str = "solar_pv",
        capacity_mw: float = 100.0,
        horizon_hours: int = 72,
    ) -> Dict[str, Any]:
        return self._request(
            "POST",
            "/v1/energy/forecast",
            json_body={
                "lat": lat,
                "lon": lon,
                "asset_type": asset_type,
                "capacity_mw": capacity_mw,
                "horizon_hours": horizon_hours,
            },
        )

    def create_sr_job(
        self,
        bbox: List[float],
        task: str = "sr_1m_4band",
        include_sar_osm_priors: bool = True,
    ) -> Dict[str, Any]:
        return self._request(
            "POST",
            "/v1/sr/jobs",
            json_body={"bbox": bbox, "task": task, "include_sar_osm_priors": include_sar_osm_priors},
            require_auth=True,
        )
