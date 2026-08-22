from fastapi import HTTPException
from app.models.object_store import object_store


def set_object(object_id: int, value: dict):
    object_store.set_object(
        object_id=object_id,
        value=value,
        source="rpc",
    )

    return None


def get_object_status(object_id: int):
    return object_store.get_object(object_id)