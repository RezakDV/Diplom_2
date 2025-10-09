import requests
from faker import Faker
from data import (
    REGISTER_USER_URL, LOGIN_USER_URL, USER_URL,
    ORDERS_URL, INGREDIENTS_URL,
)

fake = Faker()

def generate_user_data():
    return {
        "email": fake.email(),
        "password": fake.password(length=8),
        "name": fake.first_name()
    }

def register_user(user_data):
    return requests.post(REGISTER_USER_URL, json=user_data)

def login_user(email, password):
    payload = {"email": email, "password": password}
    return requests.post(LOGIN_USER_URL, json=payload)

def delete_user(token):
    headers = {"Authorization": f"Bearer {token}"}
    return requests.delete(USER_URL, headers=headers)

def update_user(token, payload):
    headers = {"Authorization": f"Bearer {token}"}
    return requests.patch(USER_URL, headers=headers, json=payload)

def get_token(email, password):
    response = login_user(email, password)
    if response.ok and response.json().get("success"):
        token = response.json()["accessToken"].split(" ")[1]
        return token
    return None

def get_ingredient_ids():
    response = requests.get(INGREDIENTS_URL)
    data = response.json()
    return [item["_id"] for item in data["data"]]

def create_order(token=None, ingredients=None):
    headers = {"Authorization": f"Bearer {token}"} if token else None
    payload = {"ingredients": ingredients or []}
    return requests.post(ORDERS_URL, headers=headers, json=payload)

def get_user_orders(token=None):
    headers = {"Authorization": f"Bearer {token}"} if token else None
    return requests.get(ORDERS_URL, headers=headers)
