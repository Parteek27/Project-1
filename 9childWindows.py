import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://the-internet.herokuapp.com/windows")
driver.find_element(By.XPATH,"//a[@href='/windows/new']").click()
time.sleep(3)
## CHILD WINDOW
    # child window is any tab which opens from the existing page we are working on
    # to transfer the driver funcs to the new window we have to switch and back to work on the desired tab
        # we have to use driver.swtich but that requires window name
        # window name can be extracted from driver.window_handles
windowsOpened = driver.window_handles # grab all windows into list
    # first window starts from [0] index and it keeps adding onwards [1],[2]
driver.switch_to.window(windowsOpened[1])
print(driver.find_element(By.TAG_NAME,"h3").text)
driver.close()
#//h3[.='Opening a new window']
driver.switch_to.window(windowsOpened[0])
print(driver.find_element(By.XPATH,"//h3[.='Opening a new window']").text)