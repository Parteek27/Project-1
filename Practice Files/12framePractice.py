import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/AutomationPractice/#top")
driver.find_element(By.CLASS_NAME,"radioButton").click()
assert driver.find_element(By.CLASS_NAME,"radioButton").is_selected()

driver.find_element(By.ID,"dropdown-class-example").click()
driver.find_element(By.XPATH,"//option[@value='option1']").click()
print(driver.find_element(By.ID,"dropdown-class-example").text)

driver.find_element(By.ID,"autocomplete").send_keys("Ind")
country = driver.find_elements(By.CSS_SELECTOR,".ui-menu-item-wrapper")
for location in country:
    if location.text == "India":
        location.click()
        break
time.sleep(3)
assert driver.find_element(By.ID,"autocomplete").get_attribute("value") == "India"

