# AgHoney 🌱🍯

**AgHoney** is an agricultural IoT honeypot framework designed for cybersecurity research.

The project emulates connected agricultural devices using publicly documented APIs and realistic device behavior. The current focus is a **Shelly XT1-inspired irrigation controller emulator** that provides RPC-compatible endpoints, maintains device state, records interactions, and presents collected telemetry through a SOC-style dashboard.

The goal of AgHoney is to create realistic agricultural IoT targets that can be safely deployed for studying reconnaissance, automated scanning, and attacker behavior.
### Device Monitoring

![AgHoney Device Dashboard](app/docs/dashboard-status.png)

### Request Analysis

![AgHoney Traffic Analysis](app/docs/dashboard-traffic.png)

---

# Project Status

 Active Development — MVP Phase

Current progress:

- ✅ Agricultural irrigation controller emulator
- ✅ FastAPI backend
- ✅ Shelly-compatible device identity endpoints
- ✅ Stateful virtual object storage
- ✅ Request logging
- ✅ Request classification
- ✅ SOC dashboard
- ✅ Docker deployment
- ✅Public honeypot deployment

---

# Architecture

```mermaid
flowchart LR

    Client["Client / Scanner"] --> API["FastAPI RPC API"]

    API --> Shelly["Shelly Compatibility Layer"]

    Shelly --> Device["Device State"]

    Device --> Simulation["Device Simulation"]

    API --> Logger["Request Logger"]

    Logger --> Dashboard["SOC Dashboard"]
```

---

# Features

## Device Emulation

AgHoney currently emulates an agricultural IoT irrigation controller.

Implemented:

- Shelly-style device identity
- RPC-style API endpoints
- Stateful virtual objects
- Irrigation zone state
- Device status reporting

---

## Shelly RPC Compatibility

AgHoney implements a subset of publicly documented Shelly RPC behavior.

Current endpoints:

| Endpoint | Status |
|---|---|
| `GET /shelly` | ✅ |
| `GET /rpc/Shelly.GetDeviceInfo` | ✅ |
| `POST /rpc/Object.Set` | ✅ |
| `GET /rpc/Object.GetStatus` | ✅ |

Planned:

| Endpoint | Status |
|---|---|
| `Shelly.GetStatus` | 🚧 |
| `Shelly.GetConfig` | 🚧 |
| `Shelly.ListMethods` | 🚧 |
| `WiFi.GetStatus` | 🚧 |
| `Service.GetInfo` | 🚧 |
| `Service.GetStatus` | 🚧 |

---

# Cybersecurity Monitoring

AgHoney collects and analyzes interactions with the simulated device.

Current capabilities:

- Structured JSONL request logging
- Client IP tracking
- User-agent logging
- Endpoint tracking
- Request classification
- SOC dashboard visualization

Example event:

```json
{
  "event": "zone_start",
  "classification": "normal",
  "client_ip": "127.0.0.1",
  "method": "POST",
  "path": "/rpc/Zone/3/start",
  "status_code": 200
}
```

---

# SOC Dashboard

AgHoney provides a monitoring dashboard showing:

- Device status
- Request statistics
- Event classifications
- Recent activity
- Endpoint usage

Dashboard:

```
http://127.0.0.1:8000/dashboard
```

API documentation:

```
http://127.0.0.1:8000/docs
```

---

# Example Interaction

## Identify Device

Request:

```bash
curl http://localhost:8000/shelly
```

Response:

```json
{
  "id": "aghoney-84fce6368be0",
  "mac": "84FCE6368BE0",
  "model": "S3XT-0S",
  "gen": 3,
  "fw_id": "20260821-001",
  "ver": "0.3.0",
  "app": "XT1",
  "auth_en": false,
  "discoverable": true
}
```

---

## Store Virtual Object State

Request:

```bash
curl -X POST http://localhost:8000/rpc/Object.Set \
-H "Content-Type: application/json" \
-d '{"id":200,"value":{"zone0":{"duration":15}}}'
```

Retrieve:

```bash
curl "http://localhost:8000/rpc/Object.GetStatus?id=200"
```

Response:

```json
{
  "value": {
    "zone0": {
      "duration": 15
    }
  },
  "source": "rpc",
  "last_update_ts": 1787359245
}
```

---

# Installation

## Clone

```bash
git clone git@github.com:piqueen314/aghoney.git
cd aghoney
```

---

## Create environment

```bash
conda create -n agsHoney python=3.12
conda activate agsHoney
```

---

## Install dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Run

```bash
uvicorn app.main:app --reload
```

---

# Roadmap to MVP

## Phase 1 — Device Identity

- [x] `GET /shelly`
- [x] `GET /rpc/Shelly.GetDeviceInfo`

---

## Phase 2 — Stateful XT1 Object

- [x] `Object.Set`
- [x] `Object.GetStatus`
- [x] Persistent object storage

---

## Phase 3 — Honeypot Core

- [x] Request logging
- [x] Request classification
- [x] SOC dashboard

---

## Phase 4 — Container Deployment

- [x] Dockerfile
- [x] Docker Compose
- [x] Persistent log storage
- [x] Deployment documentation

---

## Phase 5 — Public Honeypot

- [x] Deploy AgHoney publicly
- [x] Collect real reconnaissance traffic
- [x] Analyze attacker behavior
- [x] Improve detection rules

---

# Research Purpose

AgHoney is designed for cybersecurity research and education involving agricultural IoT systems.

The project focuses on:

- Realistic device emulation
- IoT honeypot development
- Telemetry collection
- Request analysis
- Agricultural cybersecurity research

AgHoney does not control real agricultural equipment and does not include proprietary device firmware.

---

# Future Work

Planned improvements:

- Additional Shelly RPC compatibility
- Weather station emulator
- Pump controller emulator
- MQTT support
- Modbus research
- Threat scoring
- Advanced analytics
- Multi-device agricultural environments

---

# License

MIT License