import requests
import allure
import pytest
import json
from data import OrderData, ExpectedResponses
from urls import Urls


class TestOrderCreate:

    @allure.title('Проверка создания заказа с разными параметрами цвета')
    @allure.description('Согласно требованиям, система должна позволять указать в заказе один цвет самоката, выбрать '
                        'сразу оба или не указывать совсем. В тест по очереди передаются наборы данных с разными '
                        'параметрами: серый, черный, оба цвета, цвет не указан. Проверяются код и тело ответа.')
    @pytest.mark.parametrize('order_data', OrderData.order_data_list)
    def test_order_create_color_parametrize_success(self, order_data):
        """
        Тестирование создания заказа с разными вариантами цвета:
        - один цвет (GREY)
        - один цвет (BLACK)
        - оба цвета
        - без указания цвета
        """

        with allure.step("Подготовка данных запроса"):
            order_data_json = json.dumps(order_data)
            headers = {'Content-Type': 'application/json'}
        
        with allure.step("Отправка POST-запроса на создание заказа"):
            response = requests.post(Urls.URL_orders_create, data=order_data_json, headers=headers, timeout=5)
        
        with allure.step("Проверка статус-кода ответа (201 Created)"):
            assert response.status_code == ExpectedResponses.STATUS_CREATED, (
                ExpectedResponses.ERROR_STATUS_CODE.format(
                    expected=ExpectedResponses.STATUS_CREATED, 
                    actual=response.status_code
                ) + f". Ответ: {response.text}"
            )
        
        with allure.step("Проверка наличия обязательных полей в ответе"):
            response_json = response.json()
            
            for field in ExpectedResponses.ORDER_CREATE_FIELDS:
                assert field in response_json, (
                    ExpectedResponses.ERROR_MISSING_FIELD.format(
                        field=field, 
                        response=response_json
                    )
                )
        
        with allure.step("Проверка типа и значения поля 'track'"):
            assert isinstance(response_json['track'], int), (
                ExpectedResponses.ERROR_TRACK_TYPE.format(
                    type=type(response_json['track']), 
                    value=response_json['track']
                )
            )
            
            assert response_json['track'] > 0, (
                ExpectedResponses.ERROR_TRACK_POSITIVE.format(
                    value=response_json['track']
                )
            )

        with allure.step("Формирование динамического описания теста"):
            allure.dynamic.description(
                f"Тест пройден успешно. Создан заказ с track номером: {response_json['track']}. "
                f"Переданные данные цвета: {order_data.get('color', 'не указан')}"
            )