import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(3)

## generally name, ID, or value attributes are usually present and can simply be used
# however, let's assume all 3 are missing and we have to locate a button
buttons = driver.find_elements(By.XPATH,"//input[@type='checkbox']")
print(len(buttons))
for button in buttons:
    if button.get_attribute('value') == "option2":
        button.click()
        assert button.is_selected()
        break

## Exercise
radios = driver.find_elements(By.XPATH,"//input[@type='radio']")
print(len(radios))
for radio in radios:
    if radio.get_attribute('value') == "Radio2":
        radio.click()
        assert radio.is_selected()
        break
## if we know that the position of an element will not change then we can simply select it using [2],[3] instead of loop
# e.g.,
radios1 = driver.find_elements(By.CSS_SELECTOR,".radioButton")
radios1[2].click()
assert radios[2].is_selected()

## method: isdisplayed
assert driver.find_element(By.ID,"displayed-text").is_displayed()
driver.find_element(By.ID,"hide-textbox").click()
assert not driver.find_element(By.ID,"displayed-text").is_displayed()
