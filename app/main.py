from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Body


from app.rpc.object import set_object, get_object_status
from app.device import device
from app.logger import log_request
from app.classifier import classify_request
from app.dashboard import build_dashboard
from app.dashboard import build_dashboard
from app.dashboard import build_dashboard, recent_events
from app.rpc.shelly import get_device_info

app = FastAPI(
    title="AgHoney",
    version="0.1.0",
    description="Agricultural IoT Honeypot Framework",
)

templates = Jinja2Templates(directory="templates")

@app.middleware("http")
async def request_logger(request: Request, call_next):
    response = await call_next(request)

    event, classification = classify_request(
        request.method,
        request.url.path,
    )

    log_request(
        {
            "event": event,
            "classification": classification,
            "client_ip": request.client.host if request.client else "unknown",
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "user_agent": request.headers.get("user-agent"),
        }
    )

    return response


@app.get(
        "/", 
        tags=["AgHoney"]
        )
async def root():
    return {
        "project": "AgHoney",
        "status": "online",
    }


@app.get(
        "/rpc/System.GetStatus",
        tags=["Shelly RPC"]
        )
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

@app.post(
        "/rpc/Object.Set",
        tags=["Shelly RPC"]
        )
async def object_set(
    id: int = Body(...),
    value: dict = Body(...)
):
    return set_object(
        object_id=id,
        value=value,
    )


@app.get(
        "/rpc/Object.GetStatus",
        tags=["Shelly RPC"]
        )
async def object_get_status(id: int):
    return get_object_status(id)

@app.get(
        "/dashboard", 
        response_class=HTMLResponse,
        tags=["AgHoney Dashboard"]
        )
async def dashboard(request: Request):

    stats = build_dashboard()
    events = recent_events()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "stats": stats,
            "device": device,
            "events": events,
        },
    )

@app.get(
        "/shelly",
        tags=["Shelly RPC"]
        )
async def shelly():

    return get_device_info()

@app.get(
        "/rpc/Shelly.GetDeviceInfo",
        tags=["Shelly RPC"]
        )
async def shelly_device_info():

    return get_device_info()

@app.post(
        "/rpc/Zone/{zone_id}/start",
        tags=["AgHoney Simulation"]
        )
async def start_zone(zone_id: int):
    for zone in device.zones:
        if zone.id == zone_id:
            zone.active = True
            return {
                "success": True,
                "zone": zone_id,
            }

    raise HTTPException(status_code=404, detail="Zone not found")


@app.post(
        "/rpc/Zone/{zone_id}/stop",
        tags=["AgHoney Simulation"]
        )
async def stop_zone(zone_id: int):
    for zone in device.zones:
        if zone.id == zone_id:
            zone.active = False
            return {
                "success": True,
                "zone": zone_id,
            }

    raise HTTPException(status_code=404, detail="Zone not found")

@app.post(
        "/rpc/Object.Set",
        tags=["Shelly RPC"]
        )
async def object_set(
    id: int = Body(...),
    value: dict = Body(...)
):
    return set_object(
        object_id=id,
        value=value,
    )


@app.get(
        "/rpc/Object.GetStatus",
        tags=["Shelly RPC"]
        )
async def object_get_status(id: int):
    return get_object_status(id)