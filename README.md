# TerraEO MCP Server (`terraeo-mcp`)

[![Platform](https://img.shields.io/badge/Live_Platform-terraeo.com-0ea5e9)](https://terraeo.com)
[![Glama MCP](https://glama.ai/mcp/servers/Liux1663/terraeo-mcp/badges/score.svg)](https://glama.ai/mcp/servers/Liux1663/terraeo-mcp)
[![EUDR Desk](https://img.shields.io/badge/EU_EUDR_SAR-Live_Desk-10b981)](https://terraeo.com/eudr)
[![MCP](https://img.shields.io/badge/MCP-FastMCP_Stdio-6366f1)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)

Official **Model Context Protocol (MCP)** server, Python client & CLI for **[TerraEO](https://terraeo.com)** — giving Claude Desktop, Cursor, Windsurf, VS Code Copilot, and custom AI agents **live satellite & numerical physics tools** with **zero API key required** for starter evaluations:

1. **EU EUDR Zero-Deforestation Audits & TRACES NT GeoJSON Auto-Repair** — queries live **Copernicus Sentinel-1 RTC C-Band SAR (cloud-penetrating radar)** + **ESA WorldCover 2020 (10m)** + **10m annual land-cover change** over any global polygon, auto-repairs unclosed rings / precision / self-intersections, and returns immutable **SHA-256 audit receipts**.
2. **3D Terrain Wildfire Spread & Optimal Fuel-Break Containment** — benchmarked up to **83.5% Sorensen-Dice** overlap against held-out US NIFC/WFIGS satellite fire perimeters, cutting modeled burned exposure by up to **82%**.
3. **Live ECMWF / GFS Offshore MetOcean Windows & 72h Renewables Ramp Forecasts** — real-time significant wave height (`Hs`), `10m`/`100m` wind shear, offshore wind CTV/Jack-Up/Cable-Lay Go/No-Go windows, and `P10–P90` solar/wind generation curves.
4. **1.0m True Four-Band (`RGB + NIR`) Sentinel-2 Super-Resolution** — `r = 0.9926` NDVI spectral fidelity (`0.00m` spatial shift).

![TerraEO Live Earth Intelligence](assets/terraeo_demo.gif)

---

## Quick Start (Claude Desktop / Cursor / Windsurf)

### Option A: Zero-Install via `uvx` (straight from GitHub or PyPI)

Add to your `claude_desktop_config.json` or `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "terraeo": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/Liux1663/terraeo-mcp.git",
        "terraeo-mcp"
      ],
      "env": {
        "TERRAEO_API_KEY": ""
      }
    }
  }
}
```

*(Leave `TERRAEO_API_KEY` empty for instant zero-key evaluations, or mint a free sandbox key / upgrade to `$49–$499/mo` batch tiers at **[https://terraeo.com/workspace](https://terraeo.com/workspace)**.)*

### Option B: Local `pip` Install

```bash
pip install git+https://github.com/Liux1663/terraeo-mcp.git
terraeo-mcp
```

---

## 9 Exposed MCP Tools

| Tool Name | Zero-Key? | Description |
| :--- | :---: | :--- |
| `verify_eudr_deforestation` | Yes | Live **Copernicus Sentinel-1 SAR + ESA 2020 (10m)** deforestation check + SHA-256 receipt for wood, rubber, coffee, cocoa, palm oil, soy & cattle. |
| `repair_eu_traces_geojson` | Yes | Auto-repairs open polygon rings, duplicate vertices & precision warnings into an upload-ready **EU TRACES NT** `FeatureCollection`. |
| `optimize_3d_wildfire_firebreak` | Yes | 72h slope-wind wildfire exposure + automated GPS fuel-break containment corridor & insurance mitigation credit. |
| `list_verified_wildfire_cases` | Yes | Lists held-out US NIFC/WFIGS satellite fire verification benchmarks. |
| `replay_verified_wildfire` | Yes | Returns full Sorensen-Dice verification metrics, hectares & fireline intensity (`kW/m`) for any benchmark fire. |
| `forecast_offshore_metocean_windows` | Yes | Live **ECMWF WAM + IFS/GFS** 72h–168h safe vessel dispatch windows (`Hs`, `Tp`, `10m/100m` wind) & standby charter savings. |
| `forecast_renewables_72h_ramp` | Yes | Live 72h `P10–P90` utility solar GHI / 100m hub-wind MW forecast & wholesale grid ramp alerts. |
| `mint_free_sandbox_api_key` | Yes | Mints a free `teo_live_...` sandbox key (`5` EUDR plots, `5` wildfire runs, `10 km²` 1.0m SR). |
| `submit_1m_super_resolution_job` | Key | Submits a `10m → 1.0m` True 4-Band (`RGB+NIR`) Sentinel-2 GeoTIFF super-resolution or SAR cloud-removal job. |

---

## Example Prompts to Ask Claude / Cursor

- *"Check if this Indonesian rubber plantation polygon complies with EU EUDR 2023/1115 using Sentinel-1 radar and return a repaired EU TRACES GeoJSON: `{\"type\":\"Polygon\",\"coordinates\":[[[101.42,-0.53],[101.43,-0.53],[101.43,-0.52],[101.42,-0.52],[101.42,-0.53]]]}`"*
- *"Check live 72-hour offshore wind CTV safe transfer windows at Dogger Bank (`54.85, 3.12`) and estimate standby charter savings."*
- *"Design a 3.5 km wildfire fuel-break corridor for a 150 MW solar facility at `35.128, -119.442` under 14 m/s SW winds."*

---

## Try Online via Glama MCP Directory & Inspector

You can inspect `terraeo-mcp` before installing locally on the official **[Glama MCP Server Listing](https://glama.ai/mcp/servers/Liux1663/terraeo-mcp)**:
- Browse all 9 exposed geospatial & climate-physics tools and check the server's automated quality & security score;
- Test tool calls interactively online using **[Glama MCP Inspector](https://glama.ai/mcp/inspector)**.

<a href="https://glama.ai/mcp/servers/Liux1663/terraeo-mcp">
  <img width="380" height="200" src="https://glama.ai/mcp/servers/Liux1663/terraeo-mcp/badges/card.svg" alt="TerraEO MCP server on Glama" />
</a>

---

## Try Live in Browser (No Signup Required)

- **EU EUDR Sentinel-1 Radar Desk**: [https://terraeo.com/eudr](https://terraeo.com/eudr)
- **3D Wildfire Containment Desk**: [https://terraeo.com/fire](https://terraeo.com/fire)
- **Live Offshore MetOcean & Grid Desk**: [https://terraeo.com/energy](https://terraeo.com/energy)
- **REST API Docs & Wholesale OEM Pricing (`$0.20/plot`)**: [https://terraeo.com/docs](https://terraeo.com/docs)

## License

MIT © [TerraEO](https://terraeo.com) (`support@terraeo.com`)
