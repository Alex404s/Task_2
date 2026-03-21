import allure
from ..helpers import *
from ..data import *


class TestCreationUser:

    @allure.title('Проверка успешного создания пользователя')
    def test_new_user_success(self, api_client):      
        email = generate_random_email(10)
        password = generate_random_string(10)
        name = generate_random_string(10)        
        payload = {
            "email": email,
            "password": password,
            "name": name
        }       
        response = api_client.post_request_user(payload)
        response_text = response.json()
        
        assert response.status_code == 200
        assert response_text["user"]["email"] == email
        assert response_text["user"]["name"] == name

        api_client.delete_request(response_text["accessToken"])


    @allure.title('Проверка создания пользователя, который уже зарегистрирован')
    def test_new_already_exist_user_fail(self, new_user_with_post_delete, api_client):        
        payload = {
            "email": new_user_with_post_delete[0]["user"]["email"],
            "password": new_user_with_post_delete[1],
            "name": new_user_with_post_delete[0]["user"]["name"]
        }        
        response = api_client.post_request_user(payload)

        assert response.status_code == 403
        assert response.text == Responses.text_403_already_exists 


    @allure.title('Проверка создать пользователя и не заполнить одно из обязательных полей')
    def test_new_user_with_empty_field_fail(self, api_client):      
        email = generate_random_email(10)        
        name = generate_random_string(10)        
        payload = {
            "email": email,
            "name": name
        }       
        response = api_client.post_request_user(payload)
        
        assert response.status_code == 403
        assert response.text == Responses.text_403_required_fields




    
