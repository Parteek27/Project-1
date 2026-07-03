import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)

driver.find_element(By.XPATH,"//input[@placeholder='Enter Your Name']").send_keys("Kart")
driver.find_element(By.ID,"alertbtn").click()
time.sleep(2)

## We have to switch from driver mode to alert mode to tackle pop-up alerts
alert = driver.switch_to.alert
alertText = alert.text
print(alertText)
assert alertText == "Hello Kart, share this practice page and share your knowledge"
alert.accept() # oppo will be alert.dismiss()
time.sleep(2)
