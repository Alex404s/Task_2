import pytest
from .helpers import *
from .api_client import ApiClient


@pytest.fixture()
def new_user_with_post_delete():
    login_pass = new_user()
        
    yield login_pass    
    api_client = ApiClient()
    api_client.delete_request(login_pass[0]["accessToken"])


@pytest.fixture()
def api_client():
    api_client = ApiClient()
    return api_client