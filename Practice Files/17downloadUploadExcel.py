import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions, wait
from selenium.webdriver.support.wait import WebDriverWait

chromeOptions = webdriver.ChromeOptions()
chromeOptions.add_argument('--start-maximized')
chromeOptions.add_argument('--incognito')

fruit_name = "Apple"
driver = webdriver.Chrome(options=chromeOptions)
driver.maximize_window()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")
time.sleep(5)

driver.find_element(By.ID,"downloadButton").click()

import openpyxl

book = openpyxl.load_workbook("C:\\Users\\16476\\Downloads\\download.xlsx")

sheet = book.active

for i in range(1,sheet.max_row+1):
    for j in range(1,sheet.max_column+1):
        print(sheet.cell(row=i,column=j).value)
## UPLOADing the file
    # to upload a file the Choose button on the page must have type = "file" element
    # else, dev needs to fix it
file_input = driver.find_element(By.XPATH,"//input[@type='file']")
file_input.send_keys("C:\\Users\\16476\\Downloads\\download.xlsx")

wait1 = WebDriverWait(driver,10)
toast = (By.CSS_SELECTOR,".Toastify__toast-body div:nth-child(2)")
wait1.until(expected_conditions.visibility_of_element_located(toast))
assert driver.find_element(*toast).text == "Updated Excel Data Successfully."

# actual_price = driver.find_element(By.XPATH,"//div[text()='Apple']/parent::div/parent::div/div[@id='cell-4-undefined']")
    # the above statement is static and can be made dynamic by declaring fruit_name as variable on the top
        # and then adding it to the XPATH
    # even the column location can be dynamic same as we did for fruit_name
        # to do so, we have to locate and call the column by the name price
        # then capture it in a variable
        # that variable will also pull and store the column number and then can be used in the XPATH
priceColumn = driver.find_element(By.XPATH,"//div[text()='Price']").get_attribute("value")
actual_price = driver.find_element(By.XPATH,"//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id='cell-"+priceColumn+"-undefined']")
print(actual_price.text)

##LOCATOR XPATH
# traversing from child to parent and parent to child
# //div[text()='Apple']/parent::div/parent::div/div[@id='cell-4-undefined']