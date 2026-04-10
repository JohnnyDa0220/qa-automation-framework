from pages.login_page import LoginPage


def test_valid_login(page):
    login = LoginPage(page)
    login.open_login()
    login.login("tomsmith", "SuperSecretPassword!")

    assert "You logged into a secure area!" in login.get_flash_message()