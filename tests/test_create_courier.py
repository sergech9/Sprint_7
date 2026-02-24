import requests
from urls import BASE_URL, CREATE_COURIER, LOGIN_COURIER, DELETE_COURIER
from courier_generator import generate_random_string



class TestCreateCourier:
    def test_create_courier_succes(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        firstname = generate_random_string(10)

        response = requests.post(BASE_URL + CREATE_COURIER, data={'login':login, 'password':password, 'firstname':firstname})
        assert response.status_code == 201
        assert response.json()['ok'] == True

        login_response = requests.post(BASE_URL + LOGIN_COURIER, data={'login':login, 'password':password, 'firstname':firstname})
        courier_id = login_response.json()['id']
        requests.delete(BASE_URL + DELETE_COURIER, data={'id':courier_id})


    def test_create_duclicate_courier(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        firstname = generate_random_string(10)

        requests.post(BASE_URL + CREATE_COURIER, data={'login':login, 'password':password, 'firstname':firstname})
        response = requests.post(BASE_URL + CREATE_COURIER, data={'login':login, 'password':password, 'firstname':firstname})
        assert response.status_code == 409
        assert response.json()['message'] == 'Этот логин уже используется. Попробуйте другой.'

        login_response = requests.post(BASE_URL + LOGIN_COURIER, data={'login':login, 'password':password, 'firstname':firstname})
        courier_id = login_response.json()['id']
        requests.delete(BASE_URL + DELETE_COURIER, data={'id':courier_id})

    
    def test_create_courier_without_password(self):
        login = generate_random_string(10)
        firstname = generate_random_string(10)

        response = requests.post(BASE_URL + CREATE_COURIER, data={'login':login, 'firstname':firstname})
        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для создания учетной записи'