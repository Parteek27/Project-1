import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
    # it is a global timeout
    # and it is the max time for which the system will wait ***not fixed***
    # hence, asap the element is located the code will move to the next step instead of waiting for whole 10 secs
    # time.sleep will always use the full amount of time mentioned in the cmd
    # **implicit wait doesn't work on the findelements (plural) as it is asking for a list not particular element
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.find_element(By.XPATH,"//input[@type='search']").send_keys("ber")
time.sleep(2)

# a list gets filtered out and displayed on the website based on the send_keys
# now, we have to parse through each item and select them based on the requirement as list can change or increase/decrease
# we have to make sure to use an element that will remain constant even if the change occurs
results = driver.find_elements(By.XPATH,"//div[@class='products']/div")
print(len(results))
assert len(results) > 0
### Chaining method
for result in results:
    result.find_element(By.XPATH,"div/button").click() # chaining from the parent to child from above to for loop

driver.find_element(By.CSS_SELECTOR,"img[alt$='Cart']").click()
#time.sleep(2)
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
#time.sleep(2)
driver.find_element(By.CSS_SELECTOR,".promocode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promobtn").click()
## time.sleep is neither allowed in the real world nor is optimal because the time can vary on several factors
    # to counter this, implicit or explicit wait must be used
#time.sleep(5)
    # implicit wait
confirmation = driver.find_element(By.CSS_SELECTOR,".promoInfo")
assert confirmation.text == "Code applied ..!"
