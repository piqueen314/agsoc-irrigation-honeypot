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

    # Device status
    if path == "/rpc/System.GetStatus":
        return "status_request", "normal"

    # Zone control
    if path.startswith("/rpc/Zone/") and path.endswith("/start"):
        return "zone_start", "normal"

    if path.startswith("/rpc/Zone/") and path.endswith("/stop"):
        return "zone_stop", "normal"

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