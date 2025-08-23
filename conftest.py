import pytest
import requests
from urls import Urls
from helpers import generate_random_string  # Импортируем из helpers


# УБИРАЕМ дублирующуюся фикстуру create_courier_fixture (оставляем одну)
@pytest.fixture
def create_delete_courier():
    # Генерируем уникальные данные для каждого теста
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    
    courier_data = {
        'login': login,
        'password': password,
        'firstName': first_name
    }

    # Создаем курьера
    response = requests.post(Urls.URL_courier_create, data=courier_data)
    assert response.status_code == 201, f"Не удалось создать курьера: {response.text}"
    
    # Передаем данные созданного курьера в тест
    yield courier_data
    
    # Удаляем курьера после теста
    login_response = requests.post(Urls.URL_courier_login, data={
        'login': courier_data['login'],
        'password': courier_data['password']
    })
    
    if login_response.status_code == 200:
        courier_id = login_response.json().get('id')
        if courier_id:
            requests.delete(f'{Urls.URL_basic}api/v1/courier/{courier_id}')


@pytest.fixture()
def delete_courier():
    def _delete_courier(courier):
        courier_login = requests.post(Urls.URL_courier_login, data={
            'login': courier['login'],
            'password': courier['password']
        })
        if courier_login.status_code == 200:
            courier_id = courier_login.json().get('id')
            if courier_id:
                courier_delete = requests.delete(f'{Urls.URL_basic}api/v1/courier/{courier_id}')
                return courier_delete
        return None
    return _delete_courier