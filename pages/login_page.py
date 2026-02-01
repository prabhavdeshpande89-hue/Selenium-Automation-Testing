from selenium.webdriver.common.by import By

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    # XPATH Selector - Login Button
    def click_login_xpath(self):
        self.driver.find_element(By.XPATH, "//input[@value='Login']").click()

    # CSS Selector - Login Button
    def click_login_css(self):
        self.driver.find_element(By.CSS_SELECTOR, "input[value='Login']").click()
