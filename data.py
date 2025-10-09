BASE_URL = "https://stellarburgers.nomoreparties.site/api"

# Endpoints
REGISTER_USER_URL = f"{BASE_URL}/auth/register"
LOGIN_USER_URL = f"{BASE_URL}/auth/login"
USER_URL = f"{BASE_URL}/auth/user"
ORDERS_URL = f"{BASE_URL}/orders"
INGREDIENTS_URL = f"{BASE_URL}/ingredients"

# Error messages
USER_EXISTS_ERROR = "User already exists"
USER_WITH_EMAIL_EXISTS = "User with such email already exists"
CREDENTIALS_REQUIRED_ERROR = "Email, password and name are required fields"
WRONG_CREDENTIALS_ERROR = "email or password are incorrect"
UNAUTHORIZED_ERROR = "You should be authorised"
INGREDIENTS_REQUIRED_ERROR = "Ingredient ids must be provided"

INVALID_INGREDIENT_IDS = ["000invalid", "zzzfakeid"]
