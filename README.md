# Omni-Matrix Electroplating Studio

<p align="center"><img src="assets/social_preview.png" alt="Omni-Matrix Electroplating Studio banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/electroplating/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/electroplating/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-0ea5e9)](https://m-zeeshanbaitussalam.github.io/electroplating/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Browser-based 3D STL Electroplating Calculator & ESP32 Hardware Controller** (`Omni-Matrix Desktop OS`) — load any `.stl` mesh directly in the browser to compute its true triangle surface area, build multi-phase plating current/time sequences, and drive an ESP32 controller over **WebSocket**, **Web Serial (USB)**, or **MQTT (WSS)**.

**Live Web App:** https://m-zeeshanbaitussalam.github.io/electroplating/

## Features & Transport Modes
| Mode | Endpoint / Transport | Use Case |
|---|---|---|
| **Local WebSocket** | `ws://<esp-ip>` | Bench LAN control with low latency |
| **Hosted AP Mode** | `192.168.4.1:81` | Direct offline connection to ESP32 soft-AP |
| **Web Serial (USB)** | `115200 baud` *(Chrome/Edge)* | Direct wired USB serial without Wi-Fi |
| **Global MQTT (WSS)** | `wss://broker.hivemq.com:8884/mqtt` | Remote control with customizable topic |

- **True 3D STL Surface Area Engine:** Client-side Three.js triangle-area summation — meshes never leave your browser.
- **Structured JSON Control Protocol:** Dispatches `START_SEQUENCE` (multi-phase plating schedules) and `EMERGENCY_STOP`; displays live voltage/current telemetry.
- **4 Switchable Themes** inside a single zero-backend HTML file (`docs/index.html`).

## Local Preview & Testing
```bash
# Serve locally (recommended over file:// for Chrome/Edge Web Serial)
python -m http.server -d docs 8000

# Run hygiene checks
python -m unittest discover -s tests -v
```
*(Use **Google Chrome** or **Microsoft Edge** for Web Serial USB support.)*

## Safety Note
Electroplating chemicals and high-current DC supplies require proper ventilation, PPE, fusing, and hardware emergency-stop wiring independent of software `EMERGENCY_STOP` commands.

## Author & License
Authored by **Muhammad Zeeshan** ([GitHub](https://github.com/m-zeeshanbaitussalam)) · [MIT License](LICENSE)
