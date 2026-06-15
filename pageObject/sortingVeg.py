from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserutils import BrowserUtils


class Checkout_Veggies(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.clickPage = (By.XPATH, "//span[text()='Veg/fruit name']")
        self.sortTable = (By.XPATH, "//tr/td[1]")
    def click(self):
        self.driver.find_element(*self.clickPage).click()
    def captureSortedList(self, browserSortedVeggies=None):
        veggieWebElements = self.driver.find_elements(*self.sortTable)
        for ele in veggieWebElements:
            browserSortedVeggies.append(ele.text)
        originalBrowserSortedList = browserSortedVeggies.copy()
        browserSortedVeggies.sort()
    def assertSortedList(self, browserSortedVeggies=None, originalBrowserSortedList=None):
        assert browserSortedVeggies == originalBrowserSortedList
''' # click on column header
    
    # collect all veggie names -> BrowserSortedveggieList ( A,B, C)

    
    '''