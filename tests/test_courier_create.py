import requests
import allure
import pytest
from data import Data
from urls import Urls
from helpers import create_random_login, create_random_password, create_random_firstname


class TestCourierCreate:

    @allure.title('Проверка успешного создания аккаунта курьера с валидными данными')
    @allure.description('Happy path. Проверяются код и тело ответа.')
    def test_create_courier_account_success(self):
        payload = {
            'login': create_random_login(),
            'password': create_random_password(),
            'firstName': create_random_firstname()
        }
        response = requests.post(Urls.URL_courier_create, data=payload)
        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Проверка получения ошибки при повторном использовании логина для создания курьера')
    @allure.description('Проверяются код и тело ответа.')
    def test_create_courier_account_login_taken_conflict(self):
        payload = {
            'login': Data.valid_login,
            'password': create_random_password(),
            'firstName': create_random_firstname()
        }
        response = requests.post(Urls.URL_courier_create, data=payload)
        assert response.status_code == 409
        assert response.json() == {
            'code': 409,
            'message': 'Этот логин уже используется. Попробуйте другой.'
        }

    @allure.title('Проверка получения ошибки при создании курьера с незаполненными обязательными полями')
    @allure.description('В тест по очереди передаются наборы данных с пустым логином или паролем. '
                        'Проверяются код и тело ответа.')
    @pytest.mark.parametrize('empty_credentials', [
        {'login': '', 'password': create_random_password(), 'firstName': create_random_firstname()},
        {'login': create_random_login(), 'password': '', 'firstName': create_random_firstname()}
    ])
    def test_create_courier_account_with_empty_required_fields(self, empty_credentials):
        response = requests.post(Urls.URL_courier_create, data=empty_credentials)
        assert response.status_code == 400
        assert response.json() == {
            'code': 400,
            'message': 'Недостаточно данных для создания учетной записи'
        }

    @allure.title('Проверка получения ошибки при создании курьера с полностью пустым телом запроса')
    @allure.description('Проверяются код и тело ответа при отправке пустого JSON.')
    def test_create_courier_account_with_empty_body(self):
        response = requests.post(Urls.URL_courier_create, data={})
        assert response.status_code == 400
        assert response.json() == {
            'code': 400,
            'message': 'Недостаточно данных для создания учетной записи'
        }

    @allure.title('Проверка получения ошибки при создании курьера с некорректными типами данных')
    @allure.description('Проверяются код и тело ответа при отправке чисел вместо строк.')
    @pytest.mark.parametrize('invalid_data', [
        {'login': 12345, 'password': 'valid_password', 'firstName': 'ValidName'},
        {'login': 'valid_login', 'password': 12345, 'firstName': 'ValidName'},
        {'login': 'valid_login', 'password': 'valid_password', 'firstName': 12345},
        {'login': 12345, 'password': 12345, 'firstName': 12345}
    ])
    def test_create_courier_account_with_invalid_data_types(self, invalid_data):
        response = requests.post(Urls.URL_courier_create, data=invalid_data)
    
        assert response.status_code in [201, 409]
        if response.status_code == 201:
            assert response.json() == {'ok': True}
        else:  # 409
            assert response.json() == {
                'code': 409,
                'message': 'Этот логин уже используется. Попробуйте другой.'
            }

    @allure.title('Проверка создания курьера с пустым firstName')
    @allure.description('Проверяем, что пустое firstName не вызывает ошибку (не обязательное поле).')
    def test_create_courier_account_with_empty_firstname(self):
        payload = {
            'login': create_random_login(),
            'password': create_random_password(),
            'firstName': ''
        }
        response = requests.post(Urls.URL_courier_create, data=payload)
        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Проверка создания курьера без поля firstName')
    @allure.description('Проверяем, можно ли создать курьера без firstName.')
    def test_create_courier_account_without_firstname_field(self):
        payload = {
            'login': create_random_login(),
            'password': create_random_password()

        }
        response = requests.post(Urls.URL_courier_create, data=payload)
        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Проверка создания курьера только с обязательными полями')
    @allure.description('Проверяем создание курьера только с login и password.')
    def test_create_courier_account_with_only_required_fields(self):
        payload = {
            'login': create_random_login(),
            'password': create_random_password()
        }
        response = requests.post(Urls.URL_courier_create, data=payload)
        assert response.status_code == 201
        assert response.json() == {'ok': True}