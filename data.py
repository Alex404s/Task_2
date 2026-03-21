class URL:
    url_stellarburgers = 'https://stellarburgers.education-services.ru/'
    api_register = '/api/auth/register'
    api_user = '/api/auth/user'
    api_login = '/api/auth/login'
    api_ingredients = '/api/ingredients'
    api_orders = '/api/orders'
    
class Responses:    
    text_400_id_must_provided = '{"success":false,"message":"Ingredient ids must be provided"}'
    text_401_need_auth = '{"success":false,"message":"You should be authorised"}'
    text_401_incorrect_data = '{"success":false,"message":"email or password are incorrect"}'
    text_403_already_exists = '{"success":false,"message":"User already exists"}'
    text_403_required_fields = '{"success":false,"message":"Email, password and name are required fields"}'