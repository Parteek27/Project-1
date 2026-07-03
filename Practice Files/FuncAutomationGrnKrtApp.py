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
results = driver.find_elements(By.XPATH,"//div[@class='products']/div")
print(len(results))
assert len(results) > 0
for result in results:
    result.find_element(By.XPATH,"div/button").click() # chaining from the parent to child from above to for loop
driver.find_element(By.CSS_SELECTOR,"img[alt$='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()

## Sum of the price
prices = driver.find_elements(By.CSS_SELECTOR,"td:nth-child(5) .amount")
sum = 0
for price in prices:
    sum = sum + int(price.text)
print(sum)
assert sum == int(driver.find_element(By.CSS_SELECTOR,'.totAmt').text)
# CSS: td:nth-child(5) .amount
# XPATH: //tr/td[5]/p[@class='amount']

driver.find_element(By.CSS_SELECTOR,".promocode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promobtn").click()
wait = WebDriverWait(driver,12)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))
print(driver.find_element(By.CSS_SELECTOR,".promoInfo").text)
confirmation = driver.find_element(By.CSS_SELECTOR,".promoInfo")
assert confirmation.text == "Code applied ..!"

TotAm = int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)
print(TotAm)
DisTotAm = float(driver.find_element(By.CSS_SELECTOR,".discountAmt").text)
print(DisTotAm)
assert TotAm > DisTotAm
