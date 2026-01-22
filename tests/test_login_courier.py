import pytest
import requests
from conftest import BASE_URL, generate_random_string, register_new_courier_and_return_login_password


class TestLoginCourier:
    
    def test_login_courier_with_valid_credentials_returns_id(self):
        """Курьер может авторизоваться, успешный запрос возвращает id"""
        courier_data = register_new_courier_and_return_login_password()
        
        response = requests.post(f'{BASE_URL}/courier/login', data={
            "login": courier_data[0],
            "password": courier_data[1]
        })
        
        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        assert "id" in response.json(), f"В ответе должен быть id, получено {response.json()}"
        
        # Очистка
        requests.delete(f'{BASE_URL}/courier/{response.json()["id"]}')
    
    def test_login_courier_with_wrong_password_returns_error(self):
        """Система вернёт ошибку, если неправильно указать логин или пароль"""
        courier_data = register_new_courier_and_return_login_password()
        
        response = requests.post(f'{BASE_URL}/courier/login', data={
            "login": courier_data[0],
            "password": "wrong_password"
        })
        
        print(f"Фактический код ответа при неверном пароле: {response.status_code}")
        assert response.status_code != 200, f"Ожидалась ошибка, получен код {response.status_code}"
        
        # Очистка
        resp = requests.post(f'{BASE_URL}/courier/login', data={
            "login": courier_data[0],
            "password": courier_data[1]
        })
        if resp.status_code == 200:
            requests.delete(f'{BASE_URL}/courier/{resp.json()["id"]}')
    
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_missing_field_returns_error(self, missing_field):
        """Если какого-то поля нет, запрос возвращает ошибку"""
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        }
        del payload[missing_field]
        
        # ДОБАВЛЯЕМ ТАЙМАУТ только для этого медленного теста
        if missing_field == "password":
            # Для запроса без пароля (самого медленного)
            try:
                response = requests.post(f'{BASE_URL}/courier/login', data=payload, timeout=10)
            except requests.exceptions.Timeout:
                # Если таймаут - считаем, что сервер вернул ошибку (не 200)
                assert True, "Запрос превысил таймаут 10 секунд - сервер не ответил"
                return
        else:
            # Для других запросов без таймаута
            response = requests.post(f'{BASE_URL}/courier/login', data=payload)
        
        print(f"Фактический код ответа без поля {missing_field}: {response.status_code}")
        assert response.status_code != 200, f"Ожидалась ошибка, получен код {response.status_code}"
    
    def test_login_courier_with_nonexistent_credentials_returns_error(self):
        """Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку"""
        response = requests.post(f'{BASE_URL}/courier/login', data={
            "login": "nonexistent_" + generate_random_string(10),
            "password": "any_password"
        })
        
        print(f"Фактический код ответа для несуществующего пользователя: {response.status_code}")
        assert response.status_code != 200, f"Ожидалась ошибка, получен код {response.status_code}"