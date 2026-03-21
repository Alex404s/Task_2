import allure
from ..data import *
from ..helpers import *



class TestChangeUserData:
    @allure.title('Проверка успешного изменения email у авторизованного пользователя')
    def test_change_email_auth_user_success(self, new_user_with_post_delete, api_client):
        new_email = generate_random_email(10)
        payload = {
            "email": new_email            
        }
        response = api_client.patch_request_email(new_user_with_post_delete[0]["user"]["email"], payload, new_user_with_post_delete[0]["accessToken"])       
        response_text = response.json()

        assert response.status_code == 200        
        assert response_text["user"]["email"] == new_email
        assert response_text["user"]["name"] == new_user_with_post_delete[0]["user"]["name"]


    @allure.title('Проверка успешного изменения пароля у авторизованного пользователя')
    def test_change_password_auth_user_success(self, new_user_with_post_delete, api_client):
        new_password = generate_random_string(10)
        payload = {
            "password": new_password            
        }
        response = api_client.patch_request_password(new_user_with_post_delete[1], payload, new_user_with_post_delete[0]["accessToken"])
        response_text = response.json()
        new_payload = {
            "email" : new_user_with_post_delete[0]["user"]["email"],
            "password" : new_password
        }
        auth_with_new_password = api_client.post_request_login_user(new_payload)
        
        assert response.status_code == 200        
        assert response_text["user"]["email"] == new_user_with_post_delete[0]["user"]["email"]
        assert response_text["user"]["name"] == new_user_with_post_delete[0]["user"]["name"]
        assert auth_with_new_password.status_code == 200


    @allure.title('Проверка успешного изменения имени у авторизованного пользователя')
    def test_change_name_auth_user_success(self, new_user_with_post_delete, api_client):
        new_name = generate_random_email(10)
        payload = {            
            "name": new_name
        }        
        response = api_client.patch_request_name(new_user_with_post_delete[0]["user"]["name"], payload, new_user_with_post_delete[0]["accessToken"])
        response_text = response.json()

        assert response.status_code == 200        
        assert response_text["user"]["email"] == new_user_with_post_delete[0]["user"]["email"]
        assert response_text["user"]["name"] == new_name


    @allure.title('Проверка неуспешного изменения email у неавторизованного пользователя')
    def test_change_email_non_auth_user_fail(self, new_user_with_post_delete, api_client):
        new_email = generate_random_email(10)
        payload = {
            "email": new_email            
        }    
        response = api_client.patch_request_email(new_user_with_post_delete[0]["user"]["email"], payload)     

        assert response.status_code == 401        
        assert response.text == Responses.text_401_need_auth


    @allure.title('Проверка неуспешного изменения пароля у неавторизованного пользователя')
    def test_change_password_non_auth_user_fail(self, new_user_with_post_delete, api_client):
        new_password = generate_random_string(10)
        payload = {
            "password": new_password            
        }  
        response = api_client.patch_request_password(new_user_with_post_delete[1], payload)       

        assert response.status_code == 401        
        assert response.text == Responses.text_401_need_auth


    @allure.title('Проверка неуспешного изменения имени у неавторизованного пользователя')
    def test_change_name_non_auth_user_fail(self, new_user_with_post_delete, api_client):
        new_name = generate_random_string(10)
        payload = {
            "name": new_name            
        }
        response = api_client.patch_request_name(new_user_with_post_delete[0]["user"]["name"], payload)        

        assert response.status_code == 401        
        assert response.text == Responses.text_401_need_auth
    





    


