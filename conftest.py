import pytest
from helpers import generate_user_data, register_user, delete_user

@pytest.fixture
def registered_user():
    user_data = generate_user_data()
    response = register_user(user_data)
    token = None

    if response.ok and "accessToken" in response.json():
        token = response.json()["accessToken"].split(" ")[1]

    yield user_data, token

    if token:
        delete_user(token)


@pytest.fixture
def authorized_token(registered_user):
    _, token = registered_user
    return token
