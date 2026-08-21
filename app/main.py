from fastapi import FastAPI, HTTPException
from fastapi import Request
from app.logger import log_request

from app.device import device

app = FastAPI(
    title="AgHoney",
    version="0.1.0",
)

@app.middleware("http")
async def request_logger(request: Request, call_next):

    response = await call_next(request)

    log_request(
        {
            "client_ip": request.client.host if request.client else "unknown",
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "user_agent": request.headers.get("user-agent"),
        }
    )

    return response


@app.get("/")
async def root():

    return {
        "project": "AgHoney",
        "status": "online"
    }


@app.get("/rpc/System.GetStatus")
async def system_status():

    device.tick()

    return {
        "serial": device.serial,
        "model": device.model,
        "firmware": device.firmware,
        "uptime": device.uptime,
        "temperature": round(device.temperature, 2),
        "soil_moisture": round(device.soil_moisture, 2),
        "rainfall": device.rainfall,
        "zones": [
            {
                "id": z.id,
                "enabled": z.enabled,
                "active": z.active,
            }
            for z in device.zones
        ],
    }
from fastapi import HTTPException

@app.post("/rpc/Zone/{zone_id}/start")
async def start_zone(zone_id: int):

    for zone in device.zones:
        if zone.id == zone_id:
            zone.active = True
            return {
                "success": True,
                "zone": zone_id
            }

    raise HTTPException(status_code=404, detail="Zone not found")