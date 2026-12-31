import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, config.TIMEOUT)

    def click(self, element_id):
        self.wait.until(EC.element_to_be_clickable((By.ID, element_id))).click()
        time.sleep(config.PAUSE)

    def type(self, element_id, value):
        self.wait.until(EC.visibility_of_element_located((By.ID, element_id))).send_keys(value)

    def text(self, class_name):
        return self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, class_name))).text
