import requests
import allure
import pytest
from data import Data, ExpectedResponses
from urls import Urls


class TestCourierLogin:

    @allure.title('Проверка успешной аутентификации курьера при вводе валидных данных')
    @allure.description('Happy path. Проверяются код и тело ответa.')
    def test_courier_login_success(self, create_delete_courier):
        
        courier_data = create_delete_courier
        
        with allure.step("Отправка запроса на аутентификации с валидными данными"):
            response = requests.post(Urls.URL_courier_login, data={
                'login': courier_data['login'],
                'password': courier_data['password']
            })
        
        with allure.step("Проверка статус-кода ответа"):
            assert response.status_code == ExpectedResponses.STATUS_OK, (
                f"Ожидался статус {ExpectedResponses.STATUS_OK}, получен {response.status_code}"
            )
        
        with allure.step("Проверка тела ответа"):
            response_json = response.json()
            
            for field in ExpectedResponses.LOGIN_RESPONSE_FIELDS:
                assert field in response_json, (
                    f"В ответе отсутствует обязательное поле '{field}'. "
                    f"Полный ответ: {response_json}"
                )

    @allure.title('Проверка получения ошибки аутентификации курьера при вводе невалидных данных')
    @allure.description('В тест по очереди передаются наборы данных с несуществующим логином или неверным паролем. '
                        'Проверяются код и тело ответа.')
    @pytest.mark.parametrize('test_data, expected_status, expected_response', Data.LOGIN_INVALID_DATA)
    def test_courier_login_nonexistent_data_not_found(self, test_data, expected_status, expected_response):
        with allure.step("Отправка запроса на аутентификацию с невалидными данными"):
            response = requests.post(Urls.URL_courier_login, data=test_data)
        
        with allure.step("Проверка статус-кода ответа"):
            assert response.status_code == expected_status, (
                f"Ожидался статус {expected_status}, получен {response.status_code}"
            )
        
        with allure.step("Проверка тела ответа"):
            assert response.json() == expected_response, (
                f"Ожидался ответ {expected_response}, получен {response.json()}"
            )

    @allure.title('Проверка получения ошибки аутентификации курьера с пустым полем логина или пароля')
    @allure.description('В тест по очереди передаются наборы данных с пустым логином или паролем. '
                        'Проверяются код и тело ответа.')
    @pytest.mark.parametrize('test_data, expected_status, expected_response', Data.LOGIN_EMPTY_CREDENTIALS)
    def test_courier_login_empty_credentials_bad_request(self, test_data, expected_status, expected_response):
        with allure.step("Отправка запроса на аутентификацию с пустыми данными"):
            response = requests.post(Urls.URL_courier_login, data=test_data)
        
        with allure.step("Проверка статус-кода ответа"):
            assert response.status_code == expected_status, (
                f"Ожидался статус {expected_status}, получен {response.status_code}"
            )
        
        with allure.step("Проверка тела ответа"):
            assert response.json() == expected_response, (
                f"Ожидался ответ {expected_response}, получен {response.json()}"
            )