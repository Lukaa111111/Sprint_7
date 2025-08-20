import requests
import allure
import pytest
import json
from data import OrderData
from urls import Urls


class TestOrderCreate:

    @allure.title('Проверка создания заказа с разными параметрами цвета')
    @allure.description('Согласно требованиям, система должна позволять указать в заказе один цвет самоката, выбрать '
                        'сразу оба или не указывать совсем. В тест по очереди передаются наборы данных с разными '
                        'параметрами: серый, черный, оба цвета, цвет не указан. Проверяются код и тело ответа.')
    @pytest.mark.parametrize('order_data', [
        OrderData.order_data_grey_1,
        OrderData.order_data_black_2, 
        OrderData.order_data_two_colors_3,
        OrderData.order_data_no_colors_4
    ])
    def test_order_create_color_parametrize_success(self, order_data):
        """
        Тестирование создания заказа с разными вариантами цвета:
        - один цвет (GREY)
        - один цвет (BLACK)
        - оба цвета
        - без указания цвета
        """

        order_data_json = json.dumps(order_data)
        headers = {'Content-Type': 'application/json'}
        

        response = requests.post(Urls.URL_orders_create, data=order_data_json, headers=headers, timeout=5)
        

        assert response.status_code == 201, (
            f"Ожидался статус 201 (Created), получен {response.status_code}. "
            f"Ответ: {response.text}"
        )
        
        response_json = response.json()
        

        assert 'track' in response_json, (
            f"В ответе отсутствует обязательное поле 'track'. "
            f"Полный ответ: {response_json}"
        )
        
        assert isinstance(response_json['track'], int), (
            f"Поле 'track' должно быть integer, получен {type(response_json['track'])}. "
            f"Значение: {response_json['track']}"
        )
        
        assert response_json['track'] > 0, (
            f"Поле 'track' должно быть положительным числом, получено: {response_json['track']}"
        )

        allure.dynamic.description(
            f"Тест пройден успешно. Создан заказ с track номером: {response_json['track']}. "
            f"Переданные данные цвета: {order_data.get('color', 'не указан')}"
        )