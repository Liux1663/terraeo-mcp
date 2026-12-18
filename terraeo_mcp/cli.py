"""Command-line interface for TerraEO MCP & Earth Intelligence checks."""

from __future__ import annotations

import argparse
import json
import sys

from terraeo_mcp.client import TerraEOClient


def main() -> None:
    ap = argparse.ArgumentParser(prog="terraeo-cli", description="TerraEO EUDR, Wildfire & MetOcean CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("health", help="Check live TerraEO API status")

    p_eudr = sub.add_parser("eudr", help="Verify GeoJSON file or string for EU EUDR compliance")
    p_eudr.add_argument("geojson", help="Path to .geojson file or inline JSON string")
    p_eudr.add_argument("--commodity", default="wood")
    p_eudr.add_argument("--country", default="IDN")

    p_fire = sub.add_parser("fire", help="Run 3D wildfire fuel-break optimization")
    p_fire.add_argument("--lat", type=float, required=True)
    p_fire.add_argument("--lon", type=float, required=True)
    p_fire.add_argument("--budget-km", type=float, default=3.0)

    p_ocean = sub.add_parser("metocean", help="Compute live 72h offshore vessel windows")
    p_ocean.add_argument("--lat", type=float, default=54.85)
    p_ocean.add_argument("--lon", type=float, default=3.12)
    p_ocean.add_argument("--vessel", default="ctv_offshore_wind")

    args = ap.parse_args()
    with TerraEOClient() as client:
        if args.cmd == "health":
            res = client.health()
        elif args.cmd == "eudr":
            res = client.verify_eudr(args.geojson, commodity=args.commodity, country_iso=args.country)
        elif args.cmd == "fire":
            res = client.optimize_firebreak(lat=args.lat, lon=args.lon, firebreak_budget_km=args.budget_km)
        elif args.cmd == "metocean":
            res = client.metocean_windows(lat=args.lat, lon=args.lon, vessel_profile=args.vessel)
            res.pop("hourly_72h", None)
        else:
            sys.exit(1)
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
