import openpyxl

book = openpyxl.load_workbook("C:\\Users\\16476\\OneDrive\\Desktop\\Learning\\Python\\Book1 - Python practice.xlsx")

sheet = book.active
print(sheet.cell(row=1,column=1).value)

sheet.cell(row=2,column=2).value = "Rahul"
print(sheet.cell(row=2,column=2).value)

print(sheet.max_row)
print(sheet.max_column)

print(sheet['A5'].value)
## to print all the values in the excel sheet using for loop
'''
for i in range(1,sheet.max_row+1): # we MUST add +1 because it will start with 0 till 6 if rows are 7
    print(sheet.cell(row= i,column=1).value)
'''
## above code will publish all the first values from each row
    # modification to print all the values
'''
for i in range(1,sheet.max_row+1): # we MUST add +1 because it will start with 0 till 6 if rows are 7
    for j in range(1,sheet.max_column+1):
        print(sheet.cell(row= i,column=j).value)
'''
# let's say we need to print values of specific test case not all from the sheet
'''
for i in range(1,sheet.max_row+1): # we MUST add +1 because it will start with 0 till 6 if rows are 7
    if sheet.cell(row=i,column=1).value == "Testcase2":
        for j in range(1,sheet.max_column+1):
            print(sheet.cell(row= i,column=j).value)
'''
# save data in dictionary
Dict = {}
for i in range(1,sheet.max_row+1): # we MUST add +1 because it will start with 0 till 6 if rows are 7
    if sheet.cell(row=i,column=1).value == "Testcase2":
        for j in range(2,sheet.max_column+1):
            Dict[sheet.cell(row=1, column=j).value] = sheet.cell(row=i,column=j).value
print(Dict)
