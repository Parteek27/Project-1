import json
import os

import pytest
import sys

import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC

from pageObject import checkout_confirmation
from pageObject.ShopPage import ShopPage
from pageObject.checkout_confirmation import Checkout_Confirmation
from pageObject.loginPage import LoginPage
## in case Selenium/Pytest fails to identify the pageObject path use below to add the project path to the sys:
#sys.path.append(os.path.dirname(os.path.abspath(__file__)))

test_data_path = 'C:\\Users\\16476\\PyCharmMiscProject\\WebDriver\\data\\test_e2eTestFramework.json'
with open (test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]
@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)

def test_e2e(browserInstance,test_list_item):
    driver = browserInstance
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    loginPage = LoginPage(driver)
    print(loginPage.getTitle())
    # loginPage.login() (merged below)
# we don't want to store username and password parameters as hardcoded value
    # instead we need them dynamically setup so that if they change in the future then also these TCs will continue
    # For that, we have to centralize these locators
        # to perform this, we can define class for each page and define all the locators from each page under that class/page

    # However, the page is already on driver so we don't have to pass it again
    # hence, to avoid keep passing it in the test case, we cass create the shop_page inside the ShopPage only
#shop_page = ShopPage(driver)
    shop_page = loginPage.login(test_list_item["userEmail"],test_list_item["userPassword"])
    # in addition to the storing the values in the test dynamically or static, json files can be created to store, share and update the test data
    # and can be shared with anyone in the team to use and run the instead of editing the test suite itself
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(shop_page.getTitle())
    checkout_confirmation = shop_page.goToCart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("Ind")
    # "Ind" is a test data and must be sent from test file not the pageObject
    # in the pageObject file we declare variable that can be called upon and then that variable is used to pick up test data from the test file
    # even static message defined in the validate_order can be passed from here, but since it is static so it is not mandatory
    # and can be passed from either places
    checkout_confirmation.validate_order()
