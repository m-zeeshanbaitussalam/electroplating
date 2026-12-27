# Omni-Matrix Electroplating Studio

<p align="center"><img src="assets/social_preview.png" alt="Omni-Matrix Electroplating Studio banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/electroplating/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/electroplating/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-0ea5e9)](https://m-zeeshanbaitussalam.github.io/electroplating/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Browser-based 3D STL Electroplating Calculator & ESP32 Hardware Controller** (`Omni-Matrix Desktop OS`) — load any `.stl` mesh directly in the browser to compute its true surface area, generate multi-phase plating current/time sequences, and stream commands to an ESP32 controller over **WebSocket**, **Web Serial (USB)**, or **MQTT (WSS)**.

**Live Web App:** https://m-zeeshanbaitussalam.github.io/electroplating/

## Features
- **True 3D STL Surface Area Engine** (Three.js triangle-area summation in-browser — files never leave your computer).
- **4-Mode ESP32 Hardware Link:** Local WebSocket (`ws://`), Hosted AP (`192.168.4.1:81`), Web Serial USB (`115200 baud`), and Global MQTT over TLS (`wss://broker.hivemq.com:8884/mqtt`, customizable topic).
- **Structured JSON Protocol:** Sends `START_SEQUENCE` (multi-phase profiles) and `EMERGENCY_STOP`; displays live voltage/current telemetry.
- **4 Switchable Themes** in a zero-backend single HTML file.

## Local Preview
Open `docs/index.html` in Chrome/Edge (required for Web Serial API).

## Author & License
Authored by **Muhammad Zeeshan** · [MIT License](LICENSE)
