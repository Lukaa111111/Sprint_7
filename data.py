class Data:
    valid_login = 'rwfyzskqgy'
    valid_password = 'rqixspkzxe'
    valid_firstname = 'mkqzkqtnzd'
    valid_courier_data = {'login': 'rwfyzskqgy', 'password': 'rqixspkzxe', 'firstName': 'mkqzkqtnzd'}
    courier_data_without_name = {'login': 'rwfyzskqgy', 'password': '1234'}
    courier_data_with_wrong_password = {'login': 'rwfyzskqgy', 'password': '123456'}


class OrderData:
    order_data_grey_1 = {
        'firstName': 'Марина',
        'lastName': 'ИВанова',
        'address': 'Рижское шоссе 12',
        'metroStation': 8,
        'phone': '+79289289999',
        'rentTime': 3,
        'deliveryDate': '2025-08-31',
        'comment': ' ПРивет комарам!',
        'color': [
            'GREY'
        ]
    }

    order_data_black_2 = {
        'firstName': 'Федор',
        'lastName': 'Маркин',
        'address': 'Ленинский проспект',
        'metroStation': 10,
        'phone': '+79281001010',
        'rentTime': 7,
        'deliveryDate': '2025-08-28',
        'comment': 'Быть или не быть',
        'color': [
            'BLACK'
        ]
    }

    order_data_two_colors_3 = {
        'firstName': 'Царь',
        'lastName': 'Царевич',
        'address': 'Пещера 12',
        'metroStation': 13,
        'phone': '+79199009090',
        'rentTime': 11,
        'deliveryDate': '2025-08-30',
        'comment': 'Вперед и с песней',
        'color': [
            'BLACK', 'GREY'
        ]
    }

    order_data_no_colors_4 = {
        'firstName': 'Баз Лайтер',
        'lastName': 'Батон',
        'address': 'Город песков',
        'metroStation': 20,
        'phone': '+79000000000',
        'rentTime': 2,
        'deliveryDate': '2025-08-25',
        'comment': 'Зачем топтать мою любовь',
        'color': []
    }