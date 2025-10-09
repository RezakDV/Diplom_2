import pytest
import allure
import requests
from data import USER_URL, UNAUTHORIZED_ERROR, USER_WITH_EMAIL_EXISTS
from helpers import (
    generate_user_data,
    register_user,
    delete_user,
)

@allure.epic("Пользователь")
@allure.feature("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Изменение данных пользователя с авторизацией")
    @allure.description("Проверяем, что можно изменить любое поле (email или name) при наличии токена")
    @pytest.mark.parametrize("field", ["email", "name"])
    def test_update_user_authorized(self, registered_user, field):
        _, token = registered_user
        new_data = generate_user_data()
        if field == "email":
            new_data["email"] = f"new_{new_data['email']}"  

        payload = {field: new_data[field]}
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.patch(USER_URL, headers=headers, json=payload)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Изменение данных пользователя без авторизации")
    @allure.description("Проверяем, что при попытке изменить данные без токена возвращается 401 Unauthorized")
    @pytest.mark.parametrize("field", ["email", "name"])
    def test_update_user_unauthorized(self, field):
        new_data = generate_user_data()
        payload = {field: new_data[field]}

        response = requests.patch(USER_URL, json=payload)
        body = response.json()

        assert response.status_code == 401
        assert body["message"] == UNAUTHORIZED_ERROR

    @allure.title("Изменение email на уже существующий (403 Forbidden)")
    @allure.description("Проверяем, что нельзя изменить email на уже зарегистрированный в системе")
    def test_update_user_with_existing_email(self):
        user_data_1 = generate_user_data()
        resp_1 = register_user(user_data_1)
        token_1 = resp_1.json().get("accessToken", "").split(" ")[-1]

        user_data_2 = generate_user_data()
        resp_2 = register_user(user_data_2)
        token_2 = resp_2.json().get("accessToken", "").split(" ")[-1]

        payload = {"email": user_data_2["email"]}
        headers = {"Authorization": f"Bearer {token_1}"}
        response = requests.patch(USER_URL, headers=headers, json=payload)

        assert response.status_code == 403
        assert response.json()["message"] == USER_WITH_EMAIL_EXISTS

        delete_user(token_1)
        delete_user(token_2)
