import requests
import allure
from urls import Urls
from data import ExpectedResponses


class TestOrdersListGet:

    @allure.title('Проверка получения списка заказов')
    @allure.description('Проверяются код и тело ответа.')
    def test_orders_list_get_success(self):
        with allure.step("Отправка GET-запроса для получения списка заказов"):
            response = requests.get(Urls.URL_orders_create)
        
        with allure.step("Проверка статус-кода ответа (200 OK)"):
            assert response.status_code == ExpectedResponses.STATUS_OK, (
                ExpectedResponses.ERROR_STATUS_CODE.format(
                    expected=ExpectedResponses.STATUS_OK, 
                    actual=response.status_code
                )
            )
        
        with allure.step("Проверка структуры ответа"):
            response_data = response.json()
            
            assert isinstance(response_data.get('orders', []), list), (
                ExpectedResponses.ERROR_ORDERS_TYPE.format(
                    type=type(response_data.get('orders'))
                )
            )
        
        with allure.step("Проверка наличия обязательных полей в заказах"):
            
            orders = response_data.get('orders', [])
            assert len(orders) > 0, "Список заказов не должен быть пустым"
            
            order = orders[0]
            for field in ExpectedResponses.ORDER_LIST_FIELDS:
                assert field in order, (
                    ExpectedResponses.ERROR_MISSING_FIELD.format(
                        field=field, 
                        response=order
                    )
                )

    @allure.title('Проверка получения списка заказов с лимитом')
    @allure.description('Проверяются код и тело ответа при передаче параметра лимита.')
    def test_orders_list_get_with_limit_success(self):
        with allure.step("Подготовка параметров запроса с лимитом"):
            params = {'limit': 5}
        
        with allure.step("Отправка GET-запроса с параметром лимита"):
            response = requests.get(Urls.URL_orders_create, params=params)
        
        with allure.step("Проверка статус-кода ответа (200 OK)"):
            assert response.status_code == ExpectedResponses.STATUS_OK, (
                ExpectedResponses.ERROR_STATUS_CODE.format(
                    expected=ExpectedResponses.STATUS_OK, 
                    actual=response.status_code
                )
            )
        
        with allure.step("Проверка структуры ответа"):
            response_data = response.json()
            
            assert isinstance(response_data.get('orders', []), list), (
                ExpectedResponses.ERROR_ORDERS_TYPE.format(
                    type=type(response_data.get('orders'))
                )
            )
        
        with allure.step("Проверка соблюдения лимита заказов"):
            
            orders = response_data.get('orders', [])
            assert len(orders) > 0, "Список заказов не должен быть пустым"
            
            assert len(orders) <= params['limit'], (
                ExpectedResponses.ERROR_ORDERS_LIMIT.format(
                    actual=len(orders), 
                    expected=params['limit']
                )
            )