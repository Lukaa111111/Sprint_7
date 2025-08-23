import requests
import allure
import pytest
from data import ExpectedResponses, CourierCreateData
from urls import Urls


class TestCourierCreate:

    @allure.title('Проверка получения ошибки при повторном использовании логина для создания курьера')
    @allure.description('Проверяются код и тело ответа.')
    def test_create_courier_account_login_taken_conflict(self, create_delete_courier):
        
        existing_courier_data = create_delete_courier
        
        with allure.step("Попытка создания курьера с уже существующим логином"):
            response = requests.post(Urls.URL_courier_create, data=existing_courier_data)
        
        with allure.step("Проверка статус-кода конфликта"):
            assert response.status_code == ExpectedResponses.STATUS_CONFLICT
        
        with allure.step("Проверка тела ответа с ошибкой конфликта"):
            assert response.json() == ExpectedResponses.CREATE_ACCOUNT_LOGIN_EXISTS

    @allure.title('Проверка получения ошибки аутентификации курьера при вводе невалидных данных')
    @allure.description('В тест по очереди передаются наборы данных с несуществующим логином или неверным паролем.')
    @pytest.mark.parametrize('test_data, expected_status, expected_response', 
                             CourierCreateData.LOGIN_INVALID_DATA)
    def test_courier_login_nonexistent_data_not_found(self, test_data, expected_status, expected_response):
        with allure.step("Отправка запроса на аутентификацию с невалидными данными"):
            response = requests.post(Urls.URL_courier_login, data=test_data)
        
        with allure.step("Проверка статус-кода ответа"):
            assert response.status_code == expected_status
        
        with allure.step("Проверка тела ответа"):
            assert response.json() == expected_response

    @allure.title('Проверка получения ошибки аутентификации курьера с пустым поле логина или пароля')
    @allure.description('В тест по очереди передаются наборы данных с пустым логином или паролем.')
    @pytest.mark.parametrize('test_data, expected_status, expected_response', 
                             CourierCreateData.LOGIN_EMPTY_CREDENTIALS)
    def test_courier_login_empty_credentials_bad_request(self, test_data, expected_status, expected_response):
        with allure.step("Отправка запроса на аутентификацию с пустыми данными"):
            response = requests.post(Urls.URL_courier_login, data=test_data)
        
        with allure.step("Проверка статус-кода ответа"):
            assert response.status_code == expected_status
        
        with allure.step("Проверка тела ответа"):
            assert response.json() == expected_response