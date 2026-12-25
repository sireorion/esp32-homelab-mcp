"""
esp32-homelab-mcp: Read-only MCP tool server for local ESP32-S3 sensor nodes.
Requires: pip install fastmcp requests
"""
import os
import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("esp32-homelab")

# Point to your local Jarvis Centralen node (override via environment variable)
JARVIS_URL = os.getenv("JARVIS_URL", "http://192.168.1.50").rstrip("/")
REQUEST_TIMEOUT = 5


@mcp.tool()
def get_live_climate() -> dict:
    """
    Fetch real-time temperature, humidity, min/max stats, and clock time
    from the local ESP32-S3 Jarvis Centralen node (read-only).
    """
    try:
        res = requests.get(f"{JARVIS_URL}/data", timeout=REQUEST_TIMEOUT)
        res.raise_for_status()
        data = res.json()
        if data.get("error"):
            return {"status": "sensor_error", "detail": "DHT11 sensor unreachable"}

        return {
            "status": "ok",
            "temperature_c": data.get("currentTemp"),
            "humidity_pct": data.get("currentHum"),
            "min_temp_c": data.get("minTemp"),
            "max_temp_c": data.get("maxTemp"),
            "node_time": data.get("sysTime"),
        }
    except requests.RequestException as exc:
        return {"status": "unreachable", "detail": str(exc)}


@mcp.tool()
def get_24h_summary() -> dict:
    """
    Calculate min, max, and average temperature/humidity over the last 24h
    logged by the local ESP32-S3 node (read-only).
    """
    try:
        res = requests.get(f"{JARVIS_URL}/data", timeout=REQUEST_TIMEOUT)
        res.raise_for_status()
        hist = res.json().get("history24h", {})
        temps = hist.get("temps", [])
        hums = hist.get("hums", [])
        if not temps:
            return {"status": "no_data", "detail": "24h buffer is still empty"}

        return {
            "status": "ok",
            "samples": len(temps),
            "temp_avg_c": round(sum(temps) / len(temps), 2),
            "temp_min_c": min(temps),
            "temp_max_c": max(temps),
            "hum_avg_pct": round(sum(hums) / len(hums), 1),
        }
    except requests.RequestException as exc:
        return {"status": "unreachable", "detail": str(exc)}


if __name__ == "__main__":
    mcp.run()
