"""Smoke tests for TerraEO MCP tools & HTTP client."""

from terraeo_mcp import __version__
from terraeo_mcp.mcp_server import mcp


def test_version():
    assert __version__ == "0.1.0"


def test_mcp_server_registered():
    assert mcp.name == "terraeo"
