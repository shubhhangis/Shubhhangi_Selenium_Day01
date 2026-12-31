from driver_factory import get_driver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

driver = get_driver()

try:
    # Step 1: Login
    LoginPage(driver).login()
    print("Login successful")

    # Step 2: Sort products by price
    inventory = InventoryPage(driver)
    inventory.sort_low_to_high()

    # Step 3: Add two cheapest products
    selected_products = inventory.add_two_cheapest()

    # Step 4: Calculate expected total
    expected_total = round(
        sum(price for name, price in selected_products), 2
    )

    print(f"Expected Total: ${expected_total:.2f}")

    # Step 5: Open cart
    cart = CartPage(driver)
    cart.open()

    # Verify cart total
    actual_total = cart.total()

    assert actual_total == expected_total, (
        f"Cart total mismatch! "
        f"Expected: {expected_total}, "
        f"Actual: {actual_total}"
    )

    print("Cart total verified successfully")

    # Step 6: Checkout
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_details()

    # Step 7: Verify checkout item total
    checkout_total = checkout.item_total()

    assert checkout_total == expected_total, (
        f"Checkout total mismatch! "
        f"Expected: {expected_total}, "
        f"Actual: {checkout_total}"
    )

    print(f"Bill verified: ${checkout_total:.2f}")

    # Step 8: Complete order
    message = checkout.finish()

    assert message == "Thank you for your order!", (
        f"Unexpected confirmation: {message}"
    )

    print(message)

    # Step 9: Save screenshot
    driver.save_screenshot("homework_order_complete.png")

    print("Screenshot saved successfully")
    print("Homework completed successfully!")

finally:
    driver.quit()