import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
time.sleep(5)
driver.find_element(By.ID,"autosuggest").send_keys("Ind")
time.sleep(3)
## dynamic drop-downs option may change in order with time for e.g., India can be at 2nd today and 3rd in a few days etc.
    ## hence, CSS selector needs to be written in such a manner that it will run a loop and search for India irrespective of it's place
## find_elements will find all the elements with that class
    ##
countries = driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a") # "li(class='ui-menu-item'" has 3 elements
print(len(countries)) # len gives you the count in the list
for country in countries:
    if country.text == "India":
        country.click()
        break # break is sensible to use here as list can be very long as well and we don't want the loop to keep running even after the correct element is selected
# .text works only if the text is prebuilt and loaded asap site is loaded
# print(driver.find_element(By.ID,"autosuggest").text)
assert (driver.find_element(By.ID,"autosuggest").get_attribute("value")) == "India"
