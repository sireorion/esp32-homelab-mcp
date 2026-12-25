# esp32-homelab-mcp

A lightweight, read-only **Model Context Protocol (MCP)** server in Python that connects local ESP32-S3 sensor nodes (such as [Jarvis-Centralen](https://github.com/sireorion/Jarvis-Centralen)) to Claude and local LLM agents.

## Why?
Most homelab dashboards are built only for human eyes. This bridge exposes live environmental telemetry and 24-hour aggregates as structured, validated tools—allowing AI assistants to monitor and reason about physical hardware safely.

## Safety Design
- **Strictly read-only:** Never exposes `/reset` or arbitrary HTTP endpoints to the LLM.
- **Zero cloud dependencies:** Runs completely locally over your LAN.
- **Minimal footprint:** Runs on modest hardware with just `fastmcp` and `requests`.

## Quick Start
```bash
pip install fastmcp requests
export JARVIS_URL="http://<your-esp32-ip>"
python server.py
