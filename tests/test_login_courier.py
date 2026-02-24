import requests
from urls import BASE_URL, LOGIN_COURIER

class TestLoginCourier:
    def test_login_succes(self, courier):
        login, password = courier
        response = requests.post(BASE_URL + LOGIN_COURIER, data={'login':login, 'password':password})
        assert response.status_code == 200
        assert 'id' in response.json()

    def test_login_wrong_password(self, courier):
        login, password = courier
        response = requests.post(BASE_URL + LOGIN_COURIER, data={'login':login, 'password':'wrong_password'})
        assert response.status_code == 404
        assert response.json()['message'] == 'Учетная запись не найдена'

    def test_login_without_login(self, courier):
        login, password = courier
        response = requests.post(BASE_URL + LOGIN_COURIER, data={'password':password})
        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для входа'