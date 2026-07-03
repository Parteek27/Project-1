import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
action = ActionChains(driver)
#action.double_click()
#action.context_click()
#action.drag_and_drop() # give source and destination to drag and drop
    # action cmds must end by .perform() towards the end to execute
action.move_to_element(driver.find_element(By.XPATH,"//div[@class='mouse-hover']")).perform()
#time.sleep(2)
#action.context_click(driver.find_element(By.XPATH,"//a[@href='#top']")).perform()
time.sleep(3)
action.move_to_element(driver.find_element(By.XPATH,"//div[@class='mouse-hover']/div/a[.='Reload']")).click().perform()

action.move_to_element(driver.find_element(By.ID,"checkBoxOption1")).double_click().perform()
assert not driver.find_element(By.ID,"checkBoxOption1").is_selected()
time.sleep(3)