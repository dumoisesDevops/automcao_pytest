import requests
from src.config import settings

def test_healthcheck():
    res = requests.get(f"{settings.BASE_URL}/posts/1")
    assert res.status_code == 200
