import pytest
import requests
from urls import *
from courier_generator import register_new_courier_and_return_login_password

@pytest.fixture
def courier():
    courier_data = register_new_courier_and_return_login_password()
    login = courier_data[0]
    password = courier_data[1]

    yield login, password

    login_payload = {'login': login, 'password': password}

    login_response = requests.post(BASE_URL + LOGIN_COURIER, json=login_payload)

    if login_response.status_code == 200:
        courier_id = login_response.json()['id']
        requests.delete(BASE_URL + DELETE_COURIER.format(courier_id))