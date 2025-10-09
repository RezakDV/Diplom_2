import pytest
import allure
from data import WRONG_CREDENTIALS_ERROR
from helpers import generate_user_data, login_user

@allure.epic("Пользователь")
@allure.feature("Авторизация пользователя")
class TestLoginUser:

    @allure.title("Авторизация существующего пользователя")
    @allure.description("Проверяем успешный вход под реально зарегистрированным пользователем")
    def test_login_existing_user(self, registered_user):
        user_data, _ = registered_user
        response = login_user(user_data["email"], user_data["password"])

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Авторизация с неверными данными")
    @allure.description("Проверяем ответ при неверном email или пароле")
    @pytest.mark.parametrize("wrong_field", ["email", "password"])
    def test_login_with_wrong_credentials(self, registered_user, wrong_field):
        user_data, _ = registered_user
        payload = {
            "email": user_data["email"],
            "password": user_data["password"]
        }

        if wrong_field == "email":
            payload["email"] = generate_user_data()["email"]  
        else:
            payload["password"] = generate_user_data()["password"]  

        response = login_user(payload["email"], payload["password"])

        assert response.status_code == 401
        assert response.json()["message"] == WRONG_CREDENTIALS_ERROR
