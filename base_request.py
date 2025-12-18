import requests
import allure
import pprint


class BaseRequest:
    def __init__(self, base_url):
        self.base_url = base_url

    @allure.step ("Выполнение запроса {request_type} на {url}")
    def _request(self, url, request_type, data=None, expected_error=False):
        if request_type == 'GET':
            response = requests.get(url)
        elif request_type == 'POST':
            response = requests.post(url, json=data)  # json, чтобы тело уходило корректно
        elif request_type == 'PUT':
            response = requests.put(url, json=data)
        elif request_type == 'DELETE':
            response = requests.delete(url)
        else:
            raise ValueError(f"Unknown request type {request_type}")

        # выводим всё, что вернул сервер
        pprint.pprint(f'{request_type} {url}')
        pprint.pprint(response.status_code)
        try:
            pprint.pprint(response.json())
        except Exception:
            pprint.pprint(response.text)
        pprint.pprint("**********")

        allure.attach(str(response.status_code), "Status code:", allure.attachment_type.TEXT)
        allure.attach(response.text, "Response Body", allure.attachment_type.TEXT)

        return response

    def get(self, endpoint, endpoint_id=""):
        url = f'{self.base_url}/{endpoint}'
        if endpoint_id:
            url = f'{url}/{endpoint_id}'
        return self._request(url, 'GET')

    def post(self, endpoint, body=None):
        url = f'{self.base_url}/{endpoint}'
        return self._request(url, 'POST', data=body)

    def put(self, endpoint, endpoint_id="", body=None):
        url = f'{self.base_url}/{endpoint}'
        if endpoint_id:
            url = f'{url}/{endpoint_id}'
        return self._request(url, 'PUT', data=body)

    def delete(self, endpoint, endpoint_id=""):
        url = f'{self.base_url}/{endpoint}'
        if endpoint_id:
            url = f'{url}/{endpoint_id}'
        return self._request(url, 'DELETE')


