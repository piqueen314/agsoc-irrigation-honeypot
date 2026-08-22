import time


class ObjectStore:
    def __init__(self):
        self.objects = {}

    def set_object(self, object_id: int, value: dict, source: str = "rpc"):
        self.objects[object_id] = {
            "value": value,
            "source": source,
            "last_update_ts": int(time.time()),
        }

    def get_object(self, object_id: int):
        return self.objects.get(
            object_id,
            {
                "value": None,
                "source": "init",
                "last_update_ts": int(time.time()),
            },
        )


object_store = ObjectStore()