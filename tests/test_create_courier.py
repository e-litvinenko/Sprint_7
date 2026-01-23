import pytest
import allure
from helpers import (
    generate_courier_data,
    create_courier,
    generate_random_string
)

@allure.feature("Создание курьера")
class TestCreateCourier:
    
    @allure.title("Успешное создание курьера")
    def test_create_courier_success_shows_ok_true(self):
        """
        Проверка, что:
        - курьера можно создать;
        - успешный запрос возвращает {"ok": true};
        - возвращается код ответа 201 (Created).
        """
        # Генерируем данные для курьера
        courier_data = generate_courier_data()
        
        # Отправляем запрос на создание курьера
        response = create_courier(courier_data)
        
        # Проверяем код ответа (согласно документации API — 201 Created)
        assert response.status_code == 201, \
            f"Ожидался код ответа 201 (Created), получен {response.status_code}"
        
        # Проверяем тело ответа
        assert response.json() == {"ok": True}, \
            f"Ожидался ответ {{'ok': True}}, получен {response.json()}"
    
    
    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_shows_error(self, create_and_delete_courier):
        """Проверка, что нельзя создать двух одинаковых курьеров"""
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Попытка создания дубликата"):
            response = create_courier(courier_data)
            
        # Проверяем код ответа 409 (Conflict)
        assert response.status_code == 409, \
            f"Ожидался код ответа 409, получен {response.status_code}"
        
        # Проверяем сообщение об ошибке
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой.", \
            f"Неверное сообщение об ошибке: {response.json()['message']}"
    
    
    @allure.title("Создание курьера без обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field_shows_error(self, missing_field):
        """Проверка, что для создания курьера нужны все обязательные поля"""
        courier_data = generate_courier_data()
        del courier_data[missing_field]
        
        with allure.step(f"Создание курьера без поля {missing_field}"):
            response = create_courier(courier_data)
            
        # Проверяем код ответа 400 (Bad Request)
        assert response.status_code == 400, \
            f"Ожидался код ответа 400, получен {response.status_code}"
        
        # Проверяем сообщение об ошибке
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи", \
            f"Неверное сообщение об ошибке: {response.json()['message']}"
    
    
    @allure.title("Создание курьера с существующим логином")
    def test_create_courier_with_existing_login(self, create_and_delete_courier):
        """Проверка, что нельзя создать курьера с логином, который уже есть"""
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Попытка создания курьера с существующим логином"):
            response = create_courier({
                "login": courier_data["login"],
                "password": generate_random_string(10),
                "firstName": generate_random_string(10)
            })
            
        # Проверяем код ответа 409 (Conflict)
        assert response.status_code == 409, \
            f"Ожидался код ответа 409, получен {response.status_code}"
        
        # Проверяем сообщение об ошибке
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой.", \
            f"Неверное сообщение об ошибке: {response.json()['message']}"