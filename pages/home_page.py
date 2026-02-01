from selenium.webdriver.common.by import By

class HomePage:

    def __init__(self, driver):
        self.driver = driver

    # ID Selector - Textarea
    def type_in_textarea(self):
        self.driver.find_element(By.ID, "ta1").send_keys("My name is Chanakya")

    # NAME Selector - Search box
    def type_in_searchbox(self):
        self.driver.find_element(By.NAME, "q").send_keys("Anu")

    # CLASS NAME Selector - Dropdown button
    def click_dropdown_button(self):
        self.driver.find_element(By.CLASS_NAME, "dropbtn").click()

    # LINK TEXT Selector
    def click_compendiumdev(self):
        self.driver.find_element(By.LINK_TEXT, "compendiumdev").click()

    # PARTIAL LINK TEXT Selector
    def click_testingblog(self):
        self.driver.find_element(By.PARTIAL_LINK_TEXT, "testingblog").click()
