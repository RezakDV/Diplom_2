import allure
from helpers import create_order, get_user_orders
from data import UNAUTHORIZED_ERROR

@allure.epic("Получение заказов пользователя")
class TestGetUserOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    @allure.description("Проверяем, что авторизованный пользователь может получить свои заказы")
    def test_get_orders_authorized(self, registered_user):
        _, token = registered_user
        create_order(token=token)
        response = get_user_orders(token)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Получение заказов неавторизованного пользователя (401)")
    @allure.description("Проверяем, что неавторизованный пользователь не может получить заказы")
    def test_get_orders_unauthorized(self):
        response = get_user_orders()

        assert response.status_code == 401
        assert response.json()["message"] == UNAUTHORIZED_ERROR
