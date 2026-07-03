import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.find_element(By.XPATH,"//input[@type='search']").send_keys("ber")
time.sleep(2)

actualList = []
results = driver.find_elements(By.XPATH,"//div[@class='products']/div")
print(len(results))
assert len(results) > 0
for result in results:
    actualList.append(result.find_element(By.XPATH,"h4").text)
#    result.find_element(By.XPATH,"div/button").click() # chaining from the parent to child from above to for loop
print(actualList)

mainResult = ['Cucumber - 1 Kg','Raspberry - 1/4 Kg','Strawberry - 1/4 Kg']
print(mainResult)
assert mainResult == actualList
'''
sample = []
for samp in sample:
    samp.append(driver.find_element(By.XPATH,"//h4[@class='product-name']").text)
print(sample)'''
