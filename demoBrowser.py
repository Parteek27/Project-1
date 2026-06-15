import time

from selenium import webdriver

# in case the chrome and drive versions aren't matching on their own then below cmds can be used:
    #service_obj = Service("location of the latest driver version from the local")
    #driver = webdriver.Chrome(service = service_obj)

driver = webdriver.Chrome() #call Firefox, Edge just replace the Chrome with these, nothing else is needed to be changed
time.sleep(2)
driver.get("https://rahulshettyacademy.com")
driver.maximize_window()
print(driver.title)
driver.current_url
print(driver.current_url)
