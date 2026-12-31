from selenium import webdriver


def get_driver():
    options = webdriver.ChromeOptions()
    # stops the Chrome password warning popup
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver