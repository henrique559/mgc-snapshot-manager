from .instance_utils import name2instance
from .instance_utils import mgc_cache
from .magalu_requests import MagaluRequest, MagaluRequestPayload

class MGCInstance():
    """MGCInstance: cria uma modelagem para instancias do MGC, possibilitando pegar informações completas a partir de um nome
    """
    def __init__(self, name) -> None:
        self.instance = name2instance(name)

    def query_volumes_attached(self, device=""):
        payload = MagaluRequestPayload(product="block-storage", category="volumes")
        volumes = mgc_cache(payload, cache_file=f'.{self.name}_disk_cache.json', dir='./.cache/')["volumes"]

        volume_list = []
        volume_container = []
        device_container = []

        for volume in volumes:
            if volume.get("attachment", {}).get("instance", {}).get("id") == self.id:
                volume_list.append(volume)
                volume_container.append({"vol_name": volume["name"], "vol_id": volume["id"], "vol_device": volume["attachment"]["device"], "vol_size": volume["size"], "vol_type_id": volume["type"]["id"] })

        if device:
            for volume in volume_list:
                if volume.get("attachment", {}).get("device") == device:
                    device_container.append({"vol_name": volume["name"], "vol_id": volume["id"], "vol_device": volume["attachment"]["device"], "vol_type_id": volume["type"]["id"] })
            return device_container

        return volume_container

    @property
    def name(self):
        return self.instance["name"]

    @property
    def id(self):
        return self.instance["id"]

    @property
    def state(self):
        return self.instance["state"]

    @property
    def machine_type(self):
        return self.instance["machine_type"]
    
    @property
    def volumes(self):
        return self.query_volumes_attached()
