import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    def login(self):
        self.driver.get(config.BASE_URL)
        self.type("user-name", config.USERNAME)
        self.type("password", config.PASSWORD)
        self.click("login-button")
        self.wait.until(lambda d: "inventory" in d.current_url)
