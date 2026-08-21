# AgHoney Architecture

## Overview

AgHoney is an extensible agricultural IoT honeypot framework.

Current device:
- Irrigation Controller

## Components

- FastAPI API
- Device Simulation
- Device State
- Logging
- Docker

## Request Flow

Client
    ↓
FastAPI
    ↓
Device Emulator
    ↓
Simulation State
    ↓
JSON Response

## Planned Components

- Weather Engine
- MQTT
- Detection Rules
- Dashboard