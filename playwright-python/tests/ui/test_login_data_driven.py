import json
from pages.login_page import LoginPage


def test_login_data_driven(page):
    with open("test-data/users.json") as f:
        users = json.load(f)

    login = LoginPage(page)

    for user in users:
        login.open_login()
        login.login(user["username"], user["password"])
        assert user["expected_message"] in login.get_flash_message()