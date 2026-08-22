from asyncio import events
from pathlib import Path
import json
from collections import Counter

LOG_FILE = Path("logs/requests.jsonl")


def build_dashboard():

    stats = {
        "total_requests": 0,
        "events": Counter(),
        "classifications": Counter(),
        "paths": Counter(),
        "ips": Counter(),
    }

    if not LOG_FILE.exists():
        return stats

    with LOG_FILE.open() as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            entry = json.loads(line)
            if entry.get("event") in [
                "dashboard_view",
                "documentation",
                "api_schema",
            ]:
                continue
            stats["total_requests"] += 1

            stats["events"][entry.get("event", "unknown")] += 1
            stats["classifications"][entry.get("classification", "unknown")] += 1
            stats["paths"][entry.get("path", "")] += 1
            stats["ips"][entry.get("client_ip", "")] += 1

    return {
        "total_requests": stats["total_requests"],
        "events": dict(stats["events"]),
        "classifications": dict(stats["classifications"]),
        "top_paths": dict(stats["paths"].most_common(10)),
        "top_ips": dict(stats["ips"].most_common(10)),
    }

def recent_events(limit: int = 20):

    events = []

    if not LOG_FILE.exists():
        return events

    with LOG_FILE.open() as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            entry = json.loads(line)
            if entry.get("event") not in [
                "dashboard_view",
                "documentation",
                "api_schema",
            ]:
                events.append(entry)

    return list(reversed(events[-limit:]))