import time

import openpyxl

def update_excel_sheet(filePath, searchTerm, colName, new_value):
    book1 = openpyxl.load_workbook(filePath)
    sheet1 = book1.active
    dict = {}
    #print(sheet1.cell(row=3,column=4).value)
        #sheet1.cell(row=3,column=4).value = "900"
        #print(sheet1.cell(row=3,column=4).value)
    for i in range(1,sheet1.max_column+1):
        if sheet1.cell(row=1,column=i).value == colName:
            dict["col"] = i
    for i in range(1,sheet1.max_row+1):
        for j in range(1,sheet1.max_column+1):
            if sheet1.cell(row=i,column=j).value == searchTerm:
                dict["row1"] = i
    sheet1.cell(row=dict["row1"],column=dict["col"]).value = new_value
    book1.save(filePath)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

options = webdriver.ChromeOptions()
options.add_argument("--incognito")

fruit_name = "Apple"
value = "999"
driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(5)
file_path = "C:\\Users\\16476\\Downloads\\download.xlsx"

driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")

driver.find_element(By.ID,"downloadButton").click()
time.sleep(2)

update_excel_sheet(file_path,fruit_name,"price",value)

driver.find_element(By.XPATH,"//input[@id='fileinput']").send_keys(file_path)

wait = WebDriverWait(driver,10)
toast_locator = (By.CSS_SELECTOR,".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toast_locator))
print(toast_locator)

column_price = driver.find_element(By.XPATH,"//div[text()='Price']").get_attribute("data-column-id")
actual_price = driver.find_element(By.XPATH,"//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id='cell-"+column_price+"-undefined']").text
print(actual_price)

assert actual_price == value
