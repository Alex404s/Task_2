import requests
import allure
from ..data import URL
from ..helpers import *


class TestChangeUserData:
    @allure.title('Проверка успешного изменения email у авторизованного пользователя')
    def test_change_email_auth_user_success(self, new_user_with_post_delete):
        new_email = generate_random_email(10)
        payload = {
            "email": new_email            
        }        
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                                 params={"email": new_user_with_post_delete[0]["user"]["email"]},
                                                 headers={'Authorization': new_user_with_post_delete[0]["accessToken"]},
                                                 data= payload)
        response_text = response.json()

        assert response.status_code == 200        
        assert response_text["user"]["email"] == new_email
        assert response_text["user"]["name"] == new_user_with_post_delete[0]["user"]["name"]


    @allure.title('Проверка успешного изменения пароля у авторизованного пользователя')
    def test_change_password_auth_user_success(self, new_user_with_post_delete):
        new_password = generate_random_string(10)
        payload = {
            "password": new_password            
        }                
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                                 params={"passsword": new_user_with_post_delete[1]},
                                                 headers={'Authorization': new_user_with_post_delete[0]["accessToken"]},
                                                 data= payload)
        response_text = response.json()
        auth_with_new_password = login_user(new_user_with_post_delete[0]["user"]["email"], new_password)
        
        assert response.status_code == 200        
        assert response_text["user"]["email"] == new_user_with_post_delete[0]["user"]["email"]
        assert response_text["user"]["name"] == new_user_with_post_delete[0]["user"]["name"]
        assert auth_with_new_password.status_code == 200


    @allure.title('Проверка успешного изменения имени у авторизованного пользователя')
    def test_change_name_auth_user_success(self, new_user_with_post_delete):
        new_name = generate_random_email(10)
        payload = {            
            "name": new_name
        }        
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                                 params={"name": new_user_with_post_delete[0]["user"]["name"]},
                                                 headers={'Authorization': new_user_with_post_delete[0]["accessToken"]},
                                                 data= payload)
        response_text = response.json()

        assert response.status_code == 200        
        assert response_text["user"]["email"] == new_user_with_post_delete[0]["user"]["email"]
        assert response_text["user"]["name"] == new_name


    @allure.title('Проверка неуспешного изменения email у неавторизованного пользователя')
    def test_change_email_non_auth_user_fail(self, new_user_with_post_delete):
        new_email = generate_random_email(10)
        payload = {
            "email": new_email            
        }        
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                                 params={"email": new_user_with_post_delete[0]["user"]["email"]},
                                                 data= payload)        

        assert response.status_code == 401        
        assert response.text == '{"success":false,"message":"You should be authorised"}'


    @allure.title('Проверка неуспешного изменения пароля у неавторизованного пользователя')
    def test_change_password_non_auth_user_fail(self, new_user_with_post_delete):
        new_password = generate_random_string(10)
        payload = {
            "password": new_password            
        }        
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                                 params={"password": new_user_with_post_delete[1]},
                                                 data= payload)        

        assert response.status_code == 401        
        assert response.text == '{"success":false,"message":"You should be authorised"}'


    @allure.title('Проверка неуспешного изменения имени у неавторизованного пользователя')
    def test_change_name_non_auth_user_fail(self, new_user_with_post_delete):
        new_name = generate_random_string(10)
        payload = {
            "name": new_name            
        }        
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                                 params={"name": new_user_with_post_delete[0]["user"]["name"]},
                                                 data= payload)        

        assert response.status_code == 401        
        assert response.text == '{"success":false,"message":"You should be authorised"}'
    





    


