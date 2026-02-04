import openpyxl

def getRowCount(file,sheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    return(sheet.max_row)

def getColumnCount(file,sheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    return(sheet.max_column)

def readData(file,sheetName,rownum,columnno):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    return sheet.cell(row=rownum, column=columnno).value

def writeData(file,sheetName,rownum,columnno,data):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    sheet.cell(row=rownum, column=columnno).value = data
    workbook.save(file)

def readDataByTestCase(file, sheetName, testCaseName, columnHeader):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]

    # ---------- find column number using header ----------
    col_num = 0
    for col in range(1, sheet.max_column + 1):
        if sheet.cell(row=1, column=col).value == columnHeader:
            col_num = col
            break

    if col_num == 0:
        raise Exception(f"Column header '{columnHeader}' not found")

    # ---------- find row number using test case name ----------
    row_num = 0
    for row in range(2, sheet.max_row + 1):
        if sheet.cell(row=row, column=1).value == testCaseName:
            row_num = row
            break

    if row_num == 0:
        raise Exception(f"Test case '{testCaseName}' not found")

    return sheet.cell(row=row_num, column=col_num).value

