from selenium import webdriver

chromeOptions = webdriver.ChromeOptions()
chromeOptions.add_argument('--start-maximized')
chromeOptions.add_argument('--headless')

driver = webdriver.Chrome(options=chromeOptions)
#driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://www.google.com")

print(driver.title)