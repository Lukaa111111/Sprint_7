from datetime import datetime, timedelta
from helpers import create_random_login, create_random_password


class Data:
    # ИЗМЕНЯЕМ: убираем выполнение кода при импорте
    # Вместо этого используем свойства или методы
    @staticmethod
    def get_valid_courier_data():
        return {
            'login': create_random_login(), 
            'password': create_random_password(), 
            'firstName': create_random_login()
        }
    
    @staticmethod
    def get_courier_data_without_name():
        return {
            'login': create_random_login(), 
            'password': create_random_password()
        }
    
    @staticmethod
    def get_courier_data_with_wrong_password():
        return {
            'login': create_random_login(), 
            'password': create_random_password()
        }
    
    # Данные для тестов логина
    nonexistent_credentials_list = [
        {'login': 'nonexistent_login_123', 'password': 'random_password_456'},
        {'login': 'another_nonexistent_login', 'password': 'wrong_password_789'}
    ]
    
    empty_credentials_list = [
        {'login': '', 'password': 'random_password_123'},
        {'login': 'some_login', 'password': ''}
    ]
    
    # Данные для тестов логина с невалидными учетными данными
    LOGIN_INVALID_DATA = [
        (
            {'login': 'nonexistent_login_123', 'password': 'random_password_456'},
            404,
            {'code': 404, 'message': 'Учетная запись не найдена'}
        ),
        (
            {'login': 'existing_courier_test', 'password': 'wrong_password_789'},
            404,
            {'code': 404, 'message': 'Учетная запись не найдена'}
        )
    ]
    
    # Данные для тестов логина с пустыми полями
    LOGIN_EMPTY_CREDENTIALS = [
        (
            {'login': '', 'password': 'random_password_123'},
            400,
            {'code': 400, 'message': 'Недостаточно данных для входа'}
        ),
        (
            {'login': 'test_login', 'password': ''},
            400,
            {'code': 400, 'message': 'Недостаточно данных для входа'}
        )
    ]


class CourierCreateData:
    """Класс для тестовых данных создания курьера"""
    # Данные для теста создания с конфликтным логином
    CONFLICT_DATA = {
        'login': 'test_conflict_login', 
        'password': 'password123', 
        'firstName': 'TestCourier'
    }
    
    # Данные для теста аутентификации с невалидными данными
    LOGIN_INVALID_DATA = [
        (
            {'login': 'nonexistent_login_123', 'password': 'random_password_456'},
            404,
            {'code': 404, 'message': 'Учетная запись не найдена'}
        ),
        (
            {'login': 'existing_courier_test', 'password': 'wrong_password_789'},
            404,
            {'code': 404, 'message': 'Учетная запись не найдена'}
        )
    ]
    
    # Данные для теста с пустыми полями
    LOGIN_EMPTY_CREDENTIALS = [
        (
            {'login': '', 'password': 'random_password_123'},
            400,
            {'code': 400, 'message': 'Недостаточно данных для входа'}
        ),
        (
            {'login': 'test_login', 'password': ''},
            400,
            {'code': 400, 'message': 'Недостаточно данных для входа'}
        )
    ]


class OrderData:
    # Получаем текущую дату и добавляем несколько дней для тестовых данных
    future_date_1 = (datetime.now() + timedelta(days=10)).strftime('%Y-%m-%d')
    future_date_2 = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')
    future_date_3 = (datetime.now() + timedelta(days=9)).strftime('%Y-%m-%d')
    future_date_4 = (datetime.now() + timedelta(days=5)).strftime('%Y-%m-%d')

    order_data_grey_1 = {
        'firstName': 'Марина',
        'lastName': 'ИВанова',
        'address': 'Рижское шоссе 12',
        'metroStation': 8,
        'phone': '+79289289999',
        'rentTime': 3,
        'deliveryDate': future_date_1,
        'comment': ' ПРивет комарам!',
        'color': ['GREY']
    }

    order_data_black_2 = {
        'firstName': 'Федор',
        'lastName': 'Маркин',
        'address': 'Ленинский проспект',
        'metroStation': 10,
        'phone': '+79281001010',
        'rentTime': 7,
        'deliveryDate': future_date_2,
        'comment': 'Быть или не быть',
        'color': ['BLACK']
    }

    order_data_two_colors_3 = {
        'firstName': 'Царь',
        'lastName': 'Царевич',
        'address': 'Пещера 12',
        'metroStation': 13,
        'phone': '+79199009090',
        'rentTime': 11,
        'deliveryDate': future_date_3,
        'comment': 'Вперед и с песней',
        'color': ['BLACK', 'GREY']
    }

    order_data_no_colors_4 = {
        'firstName': 'Баз Лайтер',
        'lastName': 'Батон',
        'address': 'Город песков',
        'metroStation': 20,
        'phone': '+79000000000',
        'rentTime': 2,
        'deliveryDate': future_date_4,
        'comment': 'Зачем топтать мою любовь',
        'color': []
    }
    
    # Список заказов для параметризованного теста
    order_data_list = [
        order_data_grey_1,
        order_data_black_2, 
        order_data_two_colors_3,
        order_data_no_colors_4
    ]


class ExpectedResponses:
    """Класс для хранения ожидаемых ответов от API"""
    # Коды статусов
    STATUS_CREATED = 201
    STATUS_OK = 200
    STATUS_BAD_REQUEST = 400
    STATUS_CONFLICT = 409
    STATUS_NOT_FOUND = 404
    
    # Поля ответов
    ORDER_CREATE_FIELDS = ['track']
    COURIER_CREATE_FIELDS = ['ok']
    LOGIN_RESPONSE_FIELDS = ['id']
    ORDER_LIST_FIELDS = ['id', 'track', 'status', 'createdAt', 'updatedAt']
    
    # Сообщения об ошибках
    LOGIN_ACCOUNT_NOT_FOUND = {'code': 404, 'message': 'Учетная запись не найдена'}
    LOGIN_INSUFFICIENT_DATA = {'code': 400, 'message': 'Недостаточно данных для входа'}
    CREATE_ACCOUNT_LOGIN_EXISTS = {'code': 409, 'message': 'Этот логин уже используется. Попробуйте другой.'}
    
    # Тексты ошибок для assert сообщений
    ERROR_STATUS_CODE = "Ожидался статус {expected}, получен {actual}"
    ERROR_MISSING_FIELD = "В ответе отсутствует обязательное поле '{field}'. Полный ответ: {response}"
    ERROR_TRACK_TYPE = "Поле 'track' должно быть integer, получен {type}. Значение: {value}"
    ERROR_TRACK_POSITIVE = "Поле 'track' должно быть положительным числом, получено: {value}"
    ERROR_ORDERS_TYPE = "Поле 'orders' должно быть списком, получен {type}"
    ERROR_ORDERS_LIMIT = "Количество заказов {actual} превышает лимит {expected}"