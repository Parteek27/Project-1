import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(5)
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
## ADDING EXPLICIT WAIT to this element only
    # waiting time added
wait = WebDriverWait(driver,12)
    # wait for what element is added
        # all other features are same as implicit wait except explicit will apply to particular element only
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))

print(driver.find_element(By.CSS_SELECTOR,".promoInfo").text)
confirmation = driver.find_element(By.CSS_SELECTOR,".promoInfo")
assert confirmation.text == "Code applied ..!"


## Explicit wait
    # it comes into picture where a particular element is supposed to take more time than the normal application runtime for other elements
    # but if the time for implicit wait is increased to the max then even for other elements which should fail at 5 secs will wait for 15 secs
    # this may cause a bug in other elements to slip and performance of overall app may get impacted
    # OR in case one element is not loading after 5 secs or completely fails to show then due to implicit wait test case will wait for 15 secs to report that bug


