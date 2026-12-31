from driver_factory import get_driver
from pages.login_page import LoginPage

driver = get_driver()
try:
    LoginPage(driver).login()
    print("Login component works")
finally:
    driver.quit()
