from selenium.webdriver.common.by import By

from pageObject.ShopPage import ShopPage
from utils.browserutils import BrowserUtils

class LoginPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.signInBtn = (By.ID, "signInBtn")
    def login(self,username,password):
        self.driver.find_element(*self.username_input).send_keys(username)
        # find_element is expecting arguments not tuple, whereas in above declaration we have defined tuple ()
        # to fix that we can just add * which will split the tuple into arguments required by find_element
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.signInBtn).click()
        # driver variable is not identified by the class
        # to do so, we have to send it from the test case to the loginPage pageObject
        shop_page = ShopPage(self.driver)
        return shop_page