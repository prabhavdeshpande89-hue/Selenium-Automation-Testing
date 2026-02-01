from utils.base import BaseTest
from pages.home_page import HomePage
from pages.login_page import LoginPage

class TestFlow(BaseTest):

    def test_run(self):
        print("TEST STARTED")

        self.setup()
        driver = self.driver

        driver.get("https://omayo.blogspot.com")

        home = HomePage(driver)
        login = LoginPage(driver)

        # ID
        home.type_in_textarea()

        # NAME
        home.type_in_searchbox()

        # CLASS NAME
        home.click_dropdown_button()

        # LINK TEXT
        home.click_compendiumdev()
        driver.back()

        # PARTIAL LINK TEXT
        home.click_testingblog()
        driver.back()

        # XPATH Login
        login.click_login_xpath()

        # Close first alert
        try:
            driver.switch_to.alert.accept()
        except:
            pass

        # CSS Login
        login.click_login_css()

        # Close second alert
        try:
            driver.switch_to.alert.accept()
        except:
            pass

        print("TAKING SCREENSHOT")
        self.screenshot("final_output")

        print("TEST ENDED")
        self.teardown()


if __name__ == "__main__":
    TestFlow().test_run()
