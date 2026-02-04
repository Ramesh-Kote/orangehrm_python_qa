import pytest
from pages.LoginPage import LoginPage
from utilites.XLUtils import readData, readDataByTestCase
from utilites.config import BASE_URL
from utilites.customLogger import LogGen


class Test001:
    logger = LogGen.loggen()
    @pytest.mark.sanity
    def test_validate_homepage_title1(self, driver):

        username = readDataByTestCase("TestData/TestData.xlsx","Sheet1","TC_Login_01","Username")
        password = readDataByTestCase("TestData/TestData.xlsx","Sheet1","TC_Login_01","Password")
        expected_title = readDataByTestCase("TestData/TestData.xlsx","Sheet1","TC_Login_01","ExpectedTitle")
        login_page = LoginPage(driver)
        self.logger.info("*************** Test_001_Login *****************")
        self.logger.info("****Started Home page title test ****")
        self.logger.info("****Opening URL****")
        driver.get(BASE_URL)
        login_page.enter_username(username)
        login_page.enter_password(password)
        login_page.click_login()
        assert expected_title in driver.title
        self.logger.info("**** Home page title test passed ****")

    @pytest.mark.regression
    def test_validate_homepage_title2(self, driver):
        username = readDataByTestCase("TestData/TestData.xlsx", "Sheet1", "TC_Login_01", "Username")
        password = readDataByTestCase("TestData/TestData.xlsx", "Sheet1", "TC_Login_01", "Password")
        expected_title = readDataByTestCase("TestData/TestData.xlsx", "Sheet1", "TC_Login_01", "ExpectedTitle")
        login_page = LoginPage(driver)
        self.logger.info("*************** Test_002_Login *****************")
        self.logger.info("****Started Home page title test ****")
        self.logger.info("****Opening URL****")
        driver.get(BASE_URL)
        login_page.enter_username(username)
        self.logger.info("****Entered the username ****")
        login_page.enter_password(password)
        self.logger.info("****Entered the password ****")
        login_page.click_login()
        self.logger.info("****Clicked on login button ****")
        login_page.validate_title(expected_title)
        self.logger.info("**** Home page title test passed ****")




