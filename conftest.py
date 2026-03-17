import pytest
from .helpers import *


@pytest.fixture()
def new_user_with_post_delete():
    login_pass = new_user()
        
    yield login_pass
    
    delete_user(login_pass[0]["accessToken"])
    