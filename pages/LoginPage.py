from turtle import title
from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    # Locators
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BTN = (By.XPATH, "//button[normalize-space()='Login']")

    # Actions    
    def enter_username(self, username):
        # Changed to lowercase find_element
        self.driver.find_element(*self.USERNAME).send_keys(username)
        
    def enter_password(self, password):
        # Completing the logic for you
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def click_login(self):
        # Adding the action for the button
        self.driver.find_element(*self.LOGIN_BTN).click()

    def validate_title(self,expected_title):
        actual_title=self.driver.title
        print(actual_title)
        assert actual_title == expected_title, "Page title is incorrect"

              