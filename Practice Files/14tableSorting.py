import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

chrome_options = webdriver.ChromeOptions()
#chrome_options.add_argument("headless")
chrome_options.add_argument("--ignore-certificate-errors")

driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()
driver.implicitly_wait(4)

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
driver.find_element(By.ID,"page-menu").click()
wait = WebDriverWait(driver,12)
wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//option[@value='20']")))
driver.find_element(By.XPATH,"//option[@value='20']").click()
assert driver.find_element(By.XPATH,"//option[@value='20']").text == "20"

driver.find_element(By.CLASS_NAME,"sort-icon").click()
time.sleep(4)

browserSort = []
veggieList = driver.find_elements(By.XPATH,"//tr/td[1]")
for element in veggieList:
    browserSort.append(element.text)
originalBrowserSort = browserSort.copy()
# when sort is applied the actual list itself will get copied
    # hence, before sorting the captured list it is needed to be stored in another variable for comparison
browserSort.sort()
assert browserSort == originalBrowserSort