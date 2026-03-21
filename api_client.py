import requests
import allure
from .data import *


class ApiClient:
    @allure.step('Запрос на удаление пользователя')
    def delete_request(self, accessToken):
        response = requests.delete(f"{URL.url_stellarburgers}{URL.api_user}",
                                            headers={'Authorization': accessToken})
        return response
    

    @allure.step('Запрос на изменение email пользователя')
    def patch_request_email(self, email, payload, accessToken=None):
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                            params={"email": email},
                                            headers={'Authorization': accessToken},
                                            data= payload)
        return response
    

    @allure.step('Запрос на изменение пароля пользователя')
    def patch_request_password(self, password, payload, accessToken=None):
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                            params={"passsword": password},
                                            headers={'Authorization': accessToken},
                                            data= payload)
        return response


    @allure.step('Запрос на изменение имени пользователя')
    def patch_request_name(self, name, payload, accessToken=None):
        response = requests.patch(f"{URL.url_stellarburgers}{URL.api_user}",
                                            params={"name": name},
                                            headers={'Authorization': accessToken},
                                            data= payload)
        return response
    
    
    @allure.step('Запрос на создание заказа')
    def post_request_order(self, payload, accessToken=None):
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_orders}",
                                 headers={'Authorization': accessToken},
                                 data=payload)
        return response
    

    @allure.step('Запрос на получение заказов')
    def get_request_order_list(self, accessToken=None):
        response = requests.get(f"{URL.url_stellarburgers}{URL.api_orders}",
                                 headers={'Authorization': accessToken})
        return response
    

    @allure.step('Запрос на создание пользователя')
    def post_request_user(self, payload):
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_register}", data=payload)
        return response
    

    @allure.step('Запрос на авторизацию пользователя')
    def post_request_login_user(self, payload):       
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_login}", data=payload)
        return response