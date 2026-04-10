from .base_page import BasePage
from config.settings import BASE_URL


class LoginPage(BasePage):
    USERNAME = "#username"
    PASSWORD = "#password"
    LOGIN_BTN = "button[type='submit']"
    FLASH_MSG = "#flash"

    def open_login(self):
        self.open(f"{BASE_URL}/login")

    def login(self, username, password):
        self.page.fill(self.USERNAME, username)
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.LOGIN_BTN)

    def get_flash_message(self):
        return self.page.locator(self.FLASH_MSG).inner_text()