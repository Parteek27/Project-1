import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
'''
driver.get("https://the-internet.herokuapp.com/iframe")
# FRAMES
    # frames are embedded html which sits over your base html
    # though they look like but are not part of the base page
driver.find_element(By.XPATH,"//p[.='Your content goes here.']").click()
'''
driver.get("https://vinothqaacademy.com/iframe/")
## how to know if frames are present in a website
    # ask the dev as dev must inform tbe tester that frames have been used
    # iframe tags are present, and your syntax is failing even if it is correct
driver.switch_to.frame("employeetable")
driver.find_element(By.XPATH,"//input[@id='nameInput']").send_keys("John Doe")

driver.switch_to.default_content()
action = ActionChains(driver)
action.move_to_element(driver.find_element(By.CSS_SELECTOR,".fa-linkedin")).click().perform()
time.sleep(3)