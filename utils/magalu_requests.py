import httpx
from dotenv import load_dotenv
import json
import os
from .mgcobjects import HttpMethod, MagaluRequestPayload

class MagaluRequest():
    def __init__(self, payload) -> None:
        self.payload: MagaluRequestPayload  = payload

    def request(self) -> dict:
        '''get_requesT_magalu: Utilitário para fazer requests GET facéis para API da magalu

        >>> load = MagaluRequestPayload(product="compute", category="instances", id="647d0a62-e973-404c-a43f-94cbc2aed5d7")
        >>> request = MagaluRequest(load).request()["name"]
        >>> print(request)
        dogtag-pki
        '''
        load_dotenv()
        api_key = os.getenv('MGC_API_KEY')
        if not api_key:
            raise ValueError("Couldn't find API KEY in the OS environment")

        http_header = {"x-api-key": api_key, "Accept": 'application/json' }
        request_url = f"https://api.magalu.cloud/{self.payload.region}/{self.payload.product}/v1/{self.payload.category}"
        method = self.payload.method
        data = self.payload.data or None

        if self.payload.id:
            request_url = request_url + f"/{self.payload.id}"

        response = self._method_match(method, request_url, http_header, data)

        if response.status_code in [httpx.codes.OK, httpx.codes.ACCEPTED, 204, 202]:
            return response.json()
        else:
            raise httpx.HTTPError(f"{response.json()["message"].lower()}")


    def _method_match(self, method, request_url, http_header, data):
        if data:
            match method:
                case HttpMethod.PUT:
                        return httpx.put(request_url, headers=http_header, json=data)
                case HttpMethod.POST:
                        return httpx.post(request_url, headers=http_header, json=data)
                case HttpMethod.PATCH:
                        return httpx.patch(request_url, headers=http_header, json=data)
        else:
            match method:
                case HttpMethod.GET:
                        return httpx.get(request_url, headers=http_header)
                case HttpMethod.DELETE:
                        return httpx.delete(request_url, headers=http_header)

        raise ValueError

