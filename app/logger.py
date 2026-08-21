from pathlib import Path
import json
from datetime import datetime

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "requests.jsonl"


def log_request(entry: dict):
    """Append one JSON object per line."""
    entry["timestamp"] = datetime.utcnow().isoformat() + "Z"

    with LOG_FILE.open("a") as f:
        f.write(json.dumps(entry) + "\n")