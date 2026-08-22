from app.device import device


def get_device_info():
    """
    Return Shelly.GetDeviceInfo-compatible device information.
    """

    return {
        "id": device.device_id,
        "mac": device.mac,
        "model": device.model,
        "gen": device.generation,
        "fw_id": device.firmware_id,
        "ver": device.version,
        "app": device.application,
        "auth_en": device.authentication_enabled,
        "auth_domain": device.authentication_domain,
        "discoverable": device.discoverable,
    }
