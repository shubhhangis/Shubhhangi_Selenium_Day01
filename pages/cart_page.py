from selenium.webdriver.common.by import By
import config
from pages.base_page import BasePage


class CartPage(BasePage):
    def open(self):
        self.driver.get(config.BASE_URL + "/cart.html")

    def total(self):
        self.wait.until(lambda d: d.find_elements(By.CLASS_NAME, "inventory_item_price"))
        prices = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        return round(sum(float(p.text.replace("$", "")) for p in prices), 2)

    def remove(self, product):
        self.click("remove-" + product)

    def checkout(self):
        self.click("checkout")
