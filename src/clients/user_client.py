import requests
from src.config import settings

class UserClient:
    def __init__(self):
        self.base_url = settings.BASE_URL
        self.timeout = settings.TIMEOUT

    def get_user(self, user_id):
        return requests.get(f"{self.base_url}/users/{user_id}", timeout=self.timeout)

    def create_user(self, payload):
        return requests.post(f"{self.base_url}/users", json=payload, timeout=self.timeout)


