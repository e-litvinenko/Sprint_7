import pytest
import requests
from conftest import BASE_URL, generate_random_string, register_new_courier_and_return_login_password


class TestCreateCourier:
    
    def test_create_courier_success_shows_ok_true(self):
        """Проверка создания курьера с возвратом {"ok": true}"""
        # Создаем курьера напрямую, чтобы проверить ответ
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        # Создаем курьера и проверяем ответ
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        # Проверяем код ответа
        assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
        
        # Проверяем тело ответа
        assert response.json() == {"ok": True}, f"Ожидалось {{'ok': True}}, получено {response.json()}"
        
        # Используем функцию из задания для логина и очистки
        # Создаем список с данными для логина
        login_data = [login, password, first_name]
        
        # Очистка
        login_response = requests.post(f'{BASE_URL}/courier/login', data={
            "login": login_data[0],
            "password": login_data[1]
        })
        if login_response.status_code == 200:
            requests.delete(f'{BASE_URL}/courier/{login_response.json()["id"]}')
    
    def test_create_duplicate_courier_shows_error(self):
        """Нельзя создать двух одинаковых курьеров"""
        # Используем функцию для создания первого курьера
        courier_data = register_new_courier_and_return_login_password()
        
        # Пытаемся создать второго с такими же данными
        payload = {
            "login": courier_data[0],
            "password": courier_data[1],
            "firstName": courier_data[2]
        }
        
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        # Проверяем статус код
        assert response.status_code == 409, f"Ожидался код 409, получен {response.status_code}"
        
        # Проверяем сообщение - фиксируем фактическое сообщение
        assert "message" in response.json()
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
        
        # Очистка
        resp = requests.post(f'{BASE_URL}/courier/login', data={
            "login": courier_data[0],
            "password": courier_data[1]
        })
        if resp.status_code == 200:
            requests.delete(f'{BASE_URL}/courier/{resp.json()["id"]}')
    
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field_shows_error(self, missing_field):
        """Создание курьера без обязательного поля возвращает ошибку"""
        # Используем функцию для генерации данных
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        
        # Удаляем обязательное поле
        del payload[missing_field]
        
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        # Проверяем код ошибки
        assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
        
        # Проверяем сообщение об ошибке
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи", \
            f"Ожидалось сообщение 'Недостаточно данных для создания учетной записи', получено '{response.json()['message']}'"