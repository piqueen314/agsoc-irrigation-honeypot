# AgHoney 🌱🍯

An extensible agricultural IoT honeypot framework for cybersecurity research.

AgHoney emulates connected agricultural devices using publicly documented protocols and APIs to support cybersecurity research, threat analysis, and honeypot development.

## Current Features

- Smart irrigation controller emulator
- Stateful device simulation
- REST API built with FastAPI
- Dynamic sensor values
- Irrigation zone control
- Docker-ready architecture

## Planned Features

- Weather station emulator
- Water tank simulation
- MQTT support
- Structured JSON logging
- Web dashboard
- Detection rules
- Additional agricultural devices

## Quick Start

```bash
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

to interact with the API.

## Architecture
```mermaid
flowchart LR

    Client["Client / Internet"] --> API["FastAPI API"]

    API --> Device["Device Emulator"]
    Device --> State["Simulation State"]

    API --> Logger["Request Logger"]
    Logger --> Classifier["Request Classifier"]
    Classifier --> Logs["JSONL Logs"]

    Logs --> Dashboard["SOC Dashboard"]
```