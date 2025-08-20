import requests
import allure
import pytest
from urls import Urls


class TestOrdersListGet:

    @allure.title('Проверка получения списка заказов')
    @allure.description('Проверяются код и тело ответа.')
    def test_orders_list_get_success(self):
        response = requests.get(Urls.URL_orders_create)
        

        assert response.status_code == 200
        
        response_data = response.json()
        

        assert isinstance(response_data.get('orders', []), list)
        if response_data.get('orders'):
            assert 'id' in response_data['orders'][0]