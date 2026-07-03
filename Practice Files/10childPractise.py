import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.implicitly_wait(5)

driver.find_element(By.XPATH,"//a[@href='https://rahulshettyacademy.com/documents-request']").click()
time.sleep(3)
openWindows = driver.window_handles
driver.switch_to.window(openWindows[1])

text = driver.find_element(By.XPATH,"//p[@class='im-para red']").text
print(text)
#email = text.partition("at ")[2].partition(" with")[0]
email = [word for word in text.split() if "@" in word][0]
print(email)

driver.switch_to.window(openWindows[0])
driver.find_element(By.CSS_SELECTOR,"#username").send_keys(email)
driver.find_element(By.ID,"password").send_keys("email123")
driver.find_element(By.ID,"terms").click()
driver.find_element(By.ID,"signInBtn").click()

wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".alert-danger")))
print(driver.find_element(By.CSS_SELECTOR,".alert-danger").text)
result = driver.find_element(By.CSS_SELECTOR,".alert-danger").text
actualResult = driver.find_element(By.XPATH,"//strong[.='Incorrect']").text
assert result == actualResult
