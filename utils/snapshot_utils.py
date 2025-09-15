from .magalu_requests import MagaluRequest, MagaluRequestPayload
from .mgcobjects import HttpMethod
from datetime import datetime, timedelta, timezone

class SnapshotUtils:
    def __init__(self, volume=None) -> None:
        if volume:
            self.volume_id = volume["vol_id"]
            self.volume_name = volume["vol_name"]
            self.volume_description = ""

    def create_snapshot(self):
        today = datetime.now()
        backup_str = f"{self.volume_name}" + "_snapshot_" + today.strftime("%d_%m_%Y")

        payload = {
                "description": self.volume_description,
                "name": backup_str,
                "volume": {
                    "id": self.volume_id
                    }
                }

        request = MagaluRequestPayload(method=HttpMethod.POST, product="block-storage", category="snapshots", data=payload)

        snapshot = MagaluRequest(request).request()
        return snapshot["id"]


    def get_snapshots(self):
        payload = MagaluRequestPayload(product="block-storage", category="snapshots")

        mgc = MagaluRequest(payload)
        try:
            request = mgc.request()
        except Exception as e:
            raise e

        return request["snapshots"]

    def snapshot_older_than(self,snapshot_time, days):

        if snapshot_time.endswith("Z"):
            snapshot_time = snapshot_time.replace("Z", "+00:00")

        snapshot_expurgation_date = datetime.fromisoformat(snapshot_time) + timedelta(days=int(days))
        current_day = datetime.now(timezone.utc)

        return current_day >= snapshot_expurgation_date

    def delete_snapshot(self,id):


        payload = MagaluRequestPayload(product="block-storage", category="snapshots", method=HttpMethod.DELETE, id=id)
        mgc = MagaluRequest(payload)

        try:
            request = mgc.request()
        except Exception as e:
            raise e

        return request

    def clean_snapshots(self, days):
        snapshots = self.get_snapshots()

        for snapshot in snapshots:
            if self.snapshot_older_than(snapshot["created_at"], days):
                print(self.delete_snapshot(snapshot["id"]))
            else:
                print(f"Everything fine with {snapshot["name"]}")

        return
