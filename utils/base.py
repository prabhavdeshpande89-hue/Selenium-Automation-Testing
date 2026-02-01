from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time
import os

class BaseTest:

    def setup(self):
        service = Service(r"C:\Users\prabh\PycharmProjects\Project\drivers\chromedriver.exe")
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    def teardown(self):
        time.sleep(2)
        self.driver.quit()

    def screenshot(self, name):
        path = "C:\\Users\\prabh\\PycharmProjects\\Project\\screenshots\\"
        if not os.path.exists(path):
            os.makedirs(path)
        self.driver.save_screenshot(path + name + ".png")
