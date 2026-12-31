from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from driver_factory import get_driver

driver = get_driver()
wait = WebDriverWait(driver, 10)
try:
    # 1. Open the site and log in
    driver.get("https://www.saucedemo.com")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    time.sleep(2)
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.url_contains("inventory"))
    print("Login successful")

    # 2. Add a product and check the cart count
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    count = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))).text
    assert count == "1", "Cart count is wrong"
    time.sleep(2)

    # 3. Take a screenshot
    driver.save_screenshot("cart.png")
    print("All tests completed successfully")
finally:
    driver.quit()