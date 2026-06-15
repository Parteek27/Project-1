import time

from selenium import webdriver

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("headless")
chrome_options.add_argument("--ignore-certificate-errors")

driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/AutomationPractice/#top")

### JavaEXecutor
    # Python doesn't provide operation for scroll but java does
    # websites are mostly built on java only
    # HOWEVER, python does allow you to execute java code
        # GO TO CONSOLE and type window. >> options will start appearing
        # window.scrollTo(0,500) 0 is the top and 500 is the x-axis for pixel length
        # hence, when we enter this then the screen will scroll down to that length downwards
        # window.scrollTo(0,document.body.scrollHeight) >> cmd to go to the bottom of the page
# to execute java scripts in the python code:
driver.execute_script("window.scrollTo(0,700);")
time.sleep(3)
driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
time.sleep(3)

## TAKING Screenshot
    # screenshots will be saved in the same folder as the .py file after execution
driver.get_screenshot_as_file("13screen.png")

## running test in headless mode
    # running test without showing the execution
    # executed above
'''chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("headless")
driver = webdriver.Chrome(options=chrome_options)'''
