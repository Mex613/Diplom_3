from constants import LOGIN_URL
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    def open(self):
        self.open_url(LOGIN_URL)

    def login(self, email, password):
        self.fill_text(LoginPageLocators.EMAIL_INPUT, email)
        self.fill_text(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)
    
    