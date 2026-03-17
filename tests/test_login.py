import requests
import allure
from ..data import URL


class TestLogin:

    @allure.title('Проверка успешной авторизации пользователя')
    def test_login_success(self, new_user_with_post_delete):       
        payload = {
            "email": new_user_with_post_delete[0]["user"]["email"],
            "password": new_user_with_post_delete[1]   
        }        
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_login}", data=payload)
        response_text = response.json()

        assert response.status_code == 200
        assert response_text["user"]["email"] == new_user_with_post_delete[0]["user"]["email"]
        assert response_text["user"]["name"] == new_user_with_post_delete[0]["user"]["name"]


    @allure.title('Проверка авторизации пользователя с неверными email и паролем')
    def test_login_wrong_datas_fail(self):        
        payload = {
            "email": "Неверный email",
            "password": "Неверный пароль"   
        }        
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_login}", data=payload)
        
        assert response.status_code == 401
        assert response.text == '{"success":false,"message":"email or password are incorrect"}'
        
