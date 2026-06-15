import openpyxl
'''
def update_excel_data(filePath, searchTerm, colName, new_value):
    book1 = openpyxl.load_workbook("C:\\Users\\16476\\Downloads\\download.xlsx")
    dict ={}
    sheet1 = book1.active
    #print(sheet1.cell(row=3,column=4).value)
    #sheet1.cell(row=3,column=4).value = "900"
    #print(sheet1.cell(row=3,column=4).value)
    for i in range(1,sheet1.max_column+1):
        if sheet1.cell(row=1,column=i).value == "colName":
            dict["col"] = i
    for i in range(1,sheet1.max_row+1):
        for j in range(1,sheet1.max_column+1):
            if sheet1.cell(row=i,column=j).value == "searchTerm":
                dict["row1"] = i
    sheet1.cell(row=dict["row1"],column=dict["col"]).value = "new_value"
    book1.save(filePath)

update_excel_data("C:\\Users\\16476\\Downloads\\download.xlsx","Apple","price","1000")
'''

## another method would be to locate the required cell using same dynamic logic that was used in smartLocator
    # where using apple and price names value was located
'''Dict = {}
for i in range(1,sheet.max_row+1): # we MUST add +1 because it will start with 0 till 6 if rows are 7
    if sheet.cell(row=i,column=1).value == "Testcase2":
        for j in range(2,sheet.max_column+1):
            Dict[sheet.cell(row=1, column=j).value] = sheet.cell(row=i,column=j).value
print(Dict)
'''
'''for i in range(1,sheet1.max_row+1):
    for j in range(1,sheet1.max_column+1):
        if sheet1.cell(row=i,column=j).value == "Apple":
            if sheet1.cell(row=i,column=j).value == "price":
                print(sheet1.cell(row=i,column=j).value)'''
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
file_path = "C:\\Users\\16476\\Downloads\\download.xlsx"
update_excel_sheet("file_path","Apple","price","1000")