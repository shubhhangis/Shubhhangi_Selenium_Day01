from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class InventoryPage(BasePage):

    def sort_low_to_high(self):
        dropdown = self.driver.find_element(
            By.CLASS_NAME, "product_sort_container"
        )

        Select(dropdown).select_by_value("lohi")
        print("Products sorted by price: Low to High")

    def add_two_cheapest(self):
        products = self.driver.find_elements(
            By.CLASS_NAME, "inventory_item"
        )

        selected_products = []

        for product in products[:2]:
            name = product.find_element(
                By.CLASS_NAME, "inventory_item_name"
            ).text

            price = float(
                product.find_element(
                    By.CLASS_NAME, "inventory_item_price"
                ).text.replace("$", "")
            )

            product.find_element(
                By.TAG_NAME, "button"
            ).click()

            selected_products.append((name, price))
            print(f"Added: {name} - ${price:.2f}")

        return selected_products