from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def fill_details(self):
        self.type("first-name", "Test")
        self.type("last-name", "User")
        self.type("postal-code", "110001")
        self.click("continue")

    def item_total(self):
        return float(self.text("summary_subtotal_label").split("$")[1])

    def finish(self):
        self.click("finish")
        return self.text("complete-header")
