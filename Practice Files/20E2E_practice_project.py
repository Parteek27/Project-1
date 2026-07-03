import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

options = webdriver.ChromeOptions()
#options.add_argument('--headless')
options.add_argument('--incognito')

driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/angularpractice")

driver.find_element(By.XPATH,"//a[@href='/angularpractice/shop']").click()
time.sleep(3)
print(driver.find_element(By.CLASS_NAME,"my-4").text)

'''itemList = driver.find_elements(By.CSS_SELECTOR,".card-title")
for item in itemList:
    print(item.text)
    if item == "iphone X":
        driver.find_element(By.XPATH,"//a[.='iphone X']/parent::h4/parent::div/parent::div/div/button").click()
    elif item == "Nokia Edge":
        driver.find_element(By.XPATH,"//a[.='Nokia Edge']/parent::h4/parent::div/parent::div/div/button").click()
        break'''
driver.find_element(By.XPATH, "//a[.='iphone X']/parent::h4/parent::div/parent::div/div/button").click()
driver.find_element(By.XPATH, "//a[.='Nokia Edge']/parent::h4/parent::div/parent::div/div/button").click()
time.sleep(3)

checkout = (driver.find_element(By.CSS_SELECTOR,".nav-link.btn.btn-primary").text)
print(checkout)

driver.find_element(By.CSS_SELECTOR,".nav-link.btn.btn-primary").click()
time.sleep(3)

cost1 = driver.find_element(By.XPATH,"//strong[.='₹. 100000']").text
cost2 = driver.find_element(By.XPATH,"//strong[.='₹. 65000']").text
cost3 = int(cost1.lstrip("₹. "))
cost4 = int(cost2.lstrip("₹. "))
finalCost = (cost3 + cost4)
print(finalCost)
cost5 = int((driver.find_element(By.XPATH,"//strong[.='₹. 165000']").text).lstrip("₹. "))
print(cost5)
assert finalCost == cost5
#totalAmount = sum(cost1,cost2)
#print(totalAmount)

driver.find_element(By.XPATH,"//button[@class='btn btn-success']").click()

'''wait = WebDriverWait(driver, 10)
country = (By.CLASS_NAME,"navbar-brand")
wait.until(expected_conditions.visibility_of_element_located(country))
print(country)'''

time.sleep(3)
driver.find_element(By.ID,"country").send_keys("Can")
time.sleep(5)
driver.find_element(By.XPATH,"//a[.='Vatican City']").click()
time.sleep(3)
'''print(driver.find_element(By.XPATH,"//input[@style='width: 300px']").text)
country_name = (driver.find_element(By.ID,"country").text)
assert country_name == "Vatican City"'''

#butt = driver.find_element(By.XPATH,"//input[@id='checkbox2']").get_attribute("::before")
#button1 = butt.click()
#assert button1.is_selected()
