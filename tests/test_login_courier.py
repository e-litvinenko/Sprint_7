import pytest
import allure
from constants import BASE_URL, ENDPOINTS
from helpers import generate_random_string, login_courier

@allure.feature("Авторизация курьера")
class TestLoginCourier:
    
    @allure.title("Успешная авторизация курьера с валидными данными")
    def test_login_courier_with_valid_credentials_returns_id(self, create_and_delete_courier):
        """Курьер может авторизоваться, успешный запрос возвращает id"""
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Авторизуем курьера с валидными данными"):
            response = login_courier(courier_data["login"], courier_data["password"])
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert response.json()["id"] == courier_id
    
    @allure.title("Авторизация с неправильным паролем возвращает ошибку")
    def test_login_courier_with_wrong_password_returns_error(self, create_and_delete_courier):
        """Система вернёт ошибку, если неправильно указать пароль"""
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Авторизуем курьера с неправильным паролем"):
            response = login_courier(courier_data["login"], "wrong_password")
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
    
    @allure.title("Авторизация с неправильным логином возвращает ошибку")
    def test_login_courier_with_wrong_login_returns_error(self, create_and_delete_courier):
        """Система вернёт ошибку, если неправильно указать логин"""
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Авторизуем курьера с неправильным логином"):
            response = login_courier("wrong_login", courier_data["password"])
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
    
    @allure.title("Авторизация без обязательного поля login")
    def test_login_courier_without_login_returns_error(self):
        """Если нет поля login, запрос возвращает ошибку"""
        with allure.step("Отправляем запрос без поля login"):
            response = login_courier("", "any_password")
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"
    
    @allure.title("Авторизация без обязательного поля password")
    def test_login_courier_without_password_returns_error(self):
        """Если нет поля password, запрос возвращает ошибку"""
        with allure.step("Отправляем запрос без поля password"):
            response = login_courier("any_login", "")
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"
    
    @allure.title("Авторизация под несуществующим пользователем")
    def test_login_courier_with_nonexistent_credentials_returns_error(self):
        """Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку"""
        with allure.step("Авторизуемся под несуществующим пользователем"):
            response = login_courier(
                "nonexistent_" + generate_random_string(10),
                "any_password"
            )
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"