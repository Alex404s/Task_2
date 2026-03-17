import requests
import allure
from ..helpers import *
from ..data import URL

class TestCreationOrder:
    @allure.title('Проверка создания заказа с ингредиентами авторизованным пользователем')
    def test_create_order_auth_user_with_ingredient_success(self, new_user_with_post_delete):        
        ingredient_id = get_ingredient_id(1)
        payload = {
            "ingredients": ingredient_id
        }       
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_orders}",
                                 headers={'Authorization': new_user_with_post_delete[0]['accessToken']},
                                 data=payload)
        response_text = response.json()        
        
        assert response.status_code == 200
        assert response_text["order"]["owner"]["name"] == new_user_with_post_delete[0]["user"]["name"]        

    
    @allure.title('Проверка создания заказа с ингредиентом неавторизованным пользователем')
    def test_create_order_non_auth_user_with_ingredient_success(self):        
        ingredient_id = get_ingredient_id(1)
        payload = {
            "ingredients": ingredient_id
        }       
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_orders}", data=payload)
        response_text = response.json()        
        
        assert response.status_code == 200
        assert "owner" not in response_text["order"]

    
    @allure.title('Проверка создания заказа без ингредиентов')
    def test_create_order_without_ingredient_fail(self):       
        payload = {
            "ingredients": ''
        }       
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_orders}", data=payload)              
        
        assert response.status_code == 400
        assert response.text == '{"success":false,"message":"Ingredient ids must be provided"}'

    
    @allure.title('Проверка создания заказа с неправильным хэшом')
    def test_create_order_with_wrong_hash_fail(self):       
        payload = {
            "ingredients": '2342342'
        }       
        response = requests.post(f"{URL.url_stellarburgers}{URL.api_orders}", data=payload)              
       
        assert response.status_code == 500
        assert "Internal Server Error" in response.text

    
    @allure.title('Проверка успешного получения заказов авторизованного пользователя')
    def test_get_order_list_auth_user_success(self, new_user_with_post_delete):        

        response = requests.get(f"{URL.url_stellarburgers}{URL.api_orders}",
                                 headers={'Authorization': new_user_with_post_delete[0]['accessToken']})
        response_text = response.json()        
        
        assert response.status_code == 200
        assert "orders" in response_text


    @allure.title('Проверка неуспешного получения заказов неавторизованного пользователя')
    def test_get_order_list_non_auth_user_fail(self):       
        response = requests.get(f"{URL.url_stellarburgers}{URL.api_orders}")               
        
        assert response.status_code == 401
        assert response.text == '{"success":false,"message":"You should be authorised"}'
        
       