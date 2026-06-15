import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get('https://rahulshettyacademy.com/angularpractice/')
driver.maximize_window()
print(driver.current_url)
print(driver.title)
time.sleep(5)
## Locators: ID, XPATH, CSSSelector, Classname, name, linkText
driver.find_element(By.NAME,"email").send_keys("contact@rahulshetty.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("23we42w$@")
driver.find_element(By.ID,"exampleCheck1").click()
time.sleep(5)
# XPATH = //tagname[@attribute='value']
# CSS = tagname[attribute='value'] OR #idvalue OR .classname
driver.find_element(By.XPATH,"//input[@class='btn btn-success']").click()
driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()
driver.find_element(By.CSS_SELECTOR,"input[name='name']").send_keys("John")
# STATIC drop-downs
dropdown = Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
dropdown.select_by_index(1) # female
dropdown.select_by_index(0) # male
dropdown.select_by_visible_text("Female")
    #dropdown.select_by_value()

## Need to confirm if the submit was successful by checking the message on the top
    # class can have multiple elements separated by spaces but they are more than one class
        # e.g., class = "alert alert-success alert-dismissible"
message = driver.find_element(By.CLASS_NAME,"alert-dismissible").text
print(message)
# making sure that the test has passed
    # we are using message variable and validate if "Success" is part of it using assertion
assert "Success" in message

# if there are more than 1 elements with same XPATH then numbers (1),(2) etc can be used to pick the XPATH from  desired location
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("Hello Again")
# to clear the entered values a simple method is used called .clear
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()
