import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/angularpractice")

driver.find_element(By.XPATH,"//a[@href='/angularpractice/shop']").click()
# or a[href*='shop']
    # OR //a[contains(@href,'shop']
        # instead of calling the full href a small piece can also be used
itemlist = driver.find_elements(By.XPATH,"//div[@class='card h-100']/div/h4[@class='card-title']")
for item in itemlist:
    if item.text == "iphone X":
        driver.find_element(By.XPATH,"//a[.='iphone X']/parent::h4/parent::div/parent::div/div/button").click()
    elif item.text == "Nokia Edge":
        driver.find_element(By.XPATH,"//a[.='Nokia Edge']/parent::h4/parent::div/parent::div/div/button").click()
        break

time.sleep(4)
checkout = (driver.find_element(By.CSS_SELECTOR,".nav-link.btn.btn-primary").text)
print(checkout)
driver.find_element(By.CSS_SELECTOR,".nav-link.btn.btn-primary").click()

cost1 = driver.find_element(By.XPATH,"//strong[.='₹. 100000']").text
cost2 = driver.find_element(By.XPATH,"//strong[.='₹. 65000']").text
cost3 = int(cost1.lstrip("₹. "))
cost4 = int(cost2.lstrip("₹. "))
finalCost = (cost3 + cost4)
print(finalCost)
cost5 = int((driver.find_element(By.XPATH,"//strong[.='₹. 165000']").text).lstrip("₹. "))
print(cost5)
assert finalCost == cost5

driver.find_element(By.XPATH,"//button[@class='btn btn-success']").click()

'''wait = WebDriverWait(driver, 10)
country = (By.CLASS_NAME,"navbar-brand")
wait.until(expected_conditions.visibility_of_element_located(country))
print(country)'''
driver.find_element(By.ID,"country").send_keys("ind")
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//a[.='India']")))
driver.find_element(By.XPATH,"//a[.='India']").click()

driver.find_element(By.XPATH,"//div[@class='checkbox checkbox-primary']").click()
driver.find_element(By.CSS_SELECTOR,"input[type='submit']").click()

wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,"div[class$='alert alert-success alert-dismissible']")))
confirmationText = driver.find_element(By.CSS_SELECTOR,"div[class$='alert alert-success alert-dismissible']").text
print(confirmationText)
assert "Success! Thank you!" in confirmationText
driver.close()
