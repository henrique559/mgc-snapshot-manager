import json
from pathlib import Path
from .magalu_requests import MagaluRequest, MagaluRequestPayload

cache_file=''
class InstanceNotFoundError(Exception):
    pass

# TODO: IMPLEMENTAR TTL E ARRUMAR BUG 
def mgc_cache(payload, dir='.', cache_file='.cache.json') -> dict:
    """instance_list_cache: verifica se um cache .json existe no diretório atual e retorna um dicionário,
    se não existir, faz um request desse valor via API e cria o cache local.
    """
#   path = Path(dir)

#   if not path.exists():
#       path.mkdir()

#   filepath = Path(dir) / cache_file

#   if filepath.exists() and filepath.is_file():
#       request_cache = json.loads(filepath.read_text(encoding='UTF-8'))

#   else:
#       request_cache = MagaluRequest(payload).request()
#       filepath.write_text(json.dumps(request_cache))

    request_cache = MagaluRequest(payload).request()
    return request_cache

def name2instance(name: str) -> dict:
    '''name2id_resolver: Essa função pega o nome de alguma instância na MGC e retorna o valor do seu ID.

    >>> name2id_resolver('dogtag-pki')
    '647d0a62-e973-404c-a43f-94cbc2aed5d7'

    >>> name2id_resolver('dns-teste01')
    'c797e181-8f04-40e7-b77f-ea5ceab7b722'
    '''

    payload = MagaluRequestPayload()
    instances_list = mgc_cache(payload, cache_file='.list_cache.json', dir='./.cache/')["instances"]

    for instance in instances_list:
        if name == instance["name"]:
            return instance

    raise InstanceNotFoundError("Couldn't find this instance.")

