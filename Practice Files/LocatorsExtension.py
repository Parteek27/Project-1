import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/client/#/auth/login")
print(driver.current_url)
time.sleep(5)
# element starting with a contains link/url
driver.find_element(By.LINK_TEXT, "Forgot password?").click()
time.sleep(5)
#writing the XPATH from tag i.e., by going from parent to child
# //form/div[1] # child can be multiple so we can use [1],[2]
# //form/div[1]/input
driver.find_element(By.XPATH,"//form/div[1]/input").send_keys("demo@gamil.com")
# whereas for CCS we use spaces instead of // or /
# form div:nth-child(2) input
driver.find_element(By.CSS_SELECTOR,"form div:nth-child(2) input").send_keys("wer123")
driver.find_element(By.CSS_SELECTOR,"#confirmPassword").send_keys("wer123")
#driver.find_element(By.XPATH,"//button[@type='submit']").click()
# we can find any element based on the text as well using the XPATH which is not possible in CCS
driver.find_element(By.XPATH,"//button[text()='Save New Password']").click()
time.sleep(5)