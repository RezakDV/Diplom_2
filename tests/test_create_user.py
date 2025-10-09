import pytest
import allure
from data import (
    USER_EXISTS_ERROR,
    CREDENTIALS_REQUIRED_ERROR
)
from helpers import generate_user_data, register_user

@allure.epic("Пользователь")
@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    @allure.description("Проверяем успешное создание нового пользователя с уникальными данными")
    def test_create_unique_user(self):
        user_data = generate_user_data()
        response = register_user(user_data)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание уже зарегистрированного пользователя")
    @allure.description("Проверяем, что нельзя зарегистрировать пользователя повторно")
    def test_create_existing_user(self, registered_user):
        user_data, _ = registered_user
        response = register_user(user_data)

        assert response.status_code == 403
        assert response.json()["message"] == USER_EXISTS_ERROR

    @allure.title("Создание пользователя без обязательного поля")
    @allure.description("Проверяем, что нельзя создать пользователя без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, missing_field):
        user_data = generate_user_data()
        user_data.pop(missing_field)
        response = register_user(user_data)

        assert response.status_code == 403
        assert response.json()["message"] == CREDENTIALS_REQUIRED_ERROR
