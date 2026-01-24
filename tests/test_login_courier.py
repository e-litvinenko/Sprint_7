import pytest
import allure
from helpers import DataGenerator, api_client


@allure.feature("Авторизация курьера")
class TestLoginCourier:
    
    @allure.title("Успешная авторизация курьера с валидными данными")
    def test_login_courier_with_valid_credentials_returns_id(self, create_and_delete_courier):
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Авторизуем курьера с валидными данными"):
            response = api_client.login_courier(courier_data["login"], courier_data["password"])
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert response.json()["id"] == courier_id
    
    @allure.title("Авторизация с неправильным паролем возвращает ошибку")
    def test_login_courier_with_wrong_password_returns_error(self, create_and_delete_courier):
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Авторизуем курьера с неправильным паролем"):
            response = api_client.login_courier(courier_data["login"], "wrong_password")
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
    
    @allure.title("Авторизация с неправильным логином возвращает ошибку")
    def test_login_courier_with_wrong_login_returns_error(self, create_and_delete_courier):
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Авторизуем курьера с неправильным логином"):
            response = api_client.login_courier("wrong_login", courier_data["password"])
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
    
    @allure.title("Авторизация без обязательного поля login")
    def test_login_courier_without_login_returns_error(self):
        with allure.step("Отправляем запрос без поля login"):
            response = api_client.login_courier("", "any_password")
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"
    
    @allure.title("Авторизация без обязательного поля password")
    def test_login_courier_without_password_returns_error(self):
        with allure.step("Отправляем запрос без поля password"):
            response = api_client.login_courier("any_login", "")
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"
    
    @allure.title("Авторизация под несуществующим пользователем")
    def test_login_courier_with_nonexistent_credentials_returns_error(self):
        with allure.step("Авторизуемся под несуществующим пользователем"):
            response = api_client.login_courier(
                "nonexistent_" + DataGenerator.generate_random_string(10),
                "any_password"
            )
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"