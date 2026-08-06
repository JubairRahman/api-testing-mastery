import pytest
import requests

@pytest.fixture
def api_session():
    return requests.Session()