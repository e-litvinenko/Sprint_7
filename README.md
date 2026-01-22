#  Проект по тестированию API Яндекс Самокат
https://qa-scooter.praktikum-services.ru/

#  Описание проекта
Проект содержит автоматизированные тесты для API сервиса Яндекс Самокат. Тесты покрывают основные ручки API для работы с курьерами и заказами.

#  Документация API
https://qa-scooter.praktikum-services.ru/docs/


# Тестовые сценарии
1. Создание курьера test_create_courier.py:
Проверка успешного создания курьера - test_create_courier_success_shows_ok_true
Проверка на невозможность создания дубликата курьера - test_create_duplicate_courier_shows_error
Проверка создания курьера без обязательного поля login - test_create_courier_missing_field_shows_error (login)
Проверка создания курьера без обязательного поля password - test_create_courier_missing_field_shows_error (password)

2. Авторизация курьера test_login_courier.py:
Курьер может авторизоваться - test_login_courier_with_valid_credentials_returns_id
Система вернёт ошибку, если неправильно указать логин или пароль - test_login_courier_with_wrong_password_returns_error
Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку - test_login_courier_with_nonexistent_credentials_returns_error
Если какого-то поля нет, запрос возвращает ошибку - test_login_courier_missing_field_returns_error (login)
Если какого-то поля нет, запрос возвращает ошибку - test_login_courier_missing_field_returns_error (password)

3. Создание заказа test_create_order.py:
Можно указать один из цветов — BLACK - test_create_order_with_different_colors_returns_track
Можно указать один из цветов — GREY - test_create_order_with_different_colors_returns_track
Можно указать оба цвета - test_create_order_with_different_colors_returns_track
Можно совсем не указывать цвет (пустой массив) - test_create_order_with_different_colors_returns_track
Можно совсем не указывать цвет (отсутствие поля) - test_create_order_without_color_field_returns_track
Тело ответа содержит track - все тесты в test_create_order.py

4. Список заказов test_get_orders_list.py:
В тело ответа возвращается список заказов - test_get_orders_base
Все активные/завершенные заказы курьера - test_get_orders_with_courier_id
Все активные/завершенные заказы курьера на станциях '1' или '2' - test_get_orders_with_courier_id_and_stations
10 заказов, доступных для взятия курьером - test_get_10_orders
10 заказов, доступных для взятия курьером возле метро 'Калужская'(110) - test_get_10_orders_near_station_110