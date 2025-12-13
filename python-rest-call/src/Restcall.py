import requests

class Restcall:
    def __init__(self):
        self.requests = requests

    def get(self, url, headers=None, params=None):
        response = self.requests.get(url, headers=headers, params=params)
        return response

    def post(self, url, headers=None, data = None, json=None):
        response = self.requests.post(url, headers=headers, json=json)
        return response

    def put(self, url, headers=None, data=None, json=None):
        response = self.requests.put(url, headers=headers, data=data, json=json)
        return response

    def delete(self, url, headers=None):
        response = self.requests.delete(url, headers=headers)
        return response
