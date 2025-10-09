import allure
from data import INGREDIENTS_REQUIRED_ERROR, INVALID_INGREDIENT_IDS
from helpers import get_ingredient_ids, create_order

@allure.epic("Заказ")
@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    @allure.description("Проверяем, что заказ можно создать с токеном и корректными ингредиентами")
    def test_create_order_authorized(self, registered_user):
        _, token = registered_user
        ingredients = get_ingredient_ids()[:3]
        response = create_order(token=token, ingredients=ingredients)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без авторизации")
    @allure.description("Проверяем, что заказ можно создать без токена (API допускает)")
    def test_create_order_unauthorized(self):
        ingredients = get_ingredient_ids()[:3]
        response = create_order(ingredients=ingredients)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа с валидными ингредиентами")
    @allure.description("Проверяем, что заказ создаётся, если переданы корректные id ингредиентов")
    def test_create_order_with_valid_ingredients(self):
        ingredients = get_ingredient_ids()[:3]
        response = create_order(ingredients=ingredients)

        assert response.status_code == 200
        assert response.json()["success"] is True

    
    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Проверяем, что без ингредиентов заказ не создаётся и возвращается ошибка 400")
    def test_create_order_without_ingredients(self):
        response = create_order(ingredients=[])
        body = response.json()

        assert response.status_code == 400
        assert body["message"] == INGREDIENTS_REQUIRED_ERROR

    @allure.title("Создание заказа с невалидными id ингредиентов")
    @allure.description("Проверяем, что при передаче несуществующих id возвращается 500")
    def test_create_order_with_invalid_ids(self):
        response = create_order(ingredients=INVALID_INGREDIENT_IDS)

        assert response.status_code == 500
