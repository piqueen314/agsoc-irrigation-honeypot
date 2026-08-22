from typing import Literal

Classification = Literal[
    "normal",
    "reconnaissance",
    "suspicious",
    "unknown",
]


def classify_request(method: str, path: str) -> tuple[str, Classification]:

    # Home
    if path == "/":
        return "heartbeat", "normal"

    # Dashboard
    if path == "/dashboard":
        return "dashboard_view", "normal"

    # FastAPI documentation
    if path == "/docs":
        return "documentation", "normal"

    if path == "/openapi.json":
        return "api_schema", "normal"

    # Device identity
    if path == "/shelly":
        return "device_identity", "normal"

    # Shelly RPC
    if path == "/rpc/Shelly.GetDeviceInfo":
        return "device_info", "normal"

    # XT1 Object RPC
    if path == "/rpc/Object.Set":
        return "object_set", "normal"

    if path == "/rpc/Object.GetStatus":
        return "object_status", "normal"

    # Device status
    if path == "/rpc/System.GetStatus":
        return "status_request", "normal"

    # Zone control
    if path.startswith("/rpc/Zone/") and path.endswith("/start"):
        return "zone_start", "normal"

    if path.startswith("/rpc/Zone/") and path.endswith("/stop"):
        return "zone_stop", "normal"

    # Browser asset
    if path == "/favicon.ico":
        return "browser_asset", "normal"

    # Common recon requests
    recon_paths = {
        "/admin",
        "/login",
        "/robots.txt",
        "/.env",
        "/.git/config",
        "/wp-login.php",
    }

    if path in recon_paths:
        return "reconnaissance", "reconnaissance"

    return "unknown_request", "unknown"