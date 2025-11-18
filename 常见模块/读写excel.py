from openpyxl import *
xls=open('商品销售情况表.xlsx')
sheet_lists=xls.worksheets
sheet_name=sheet_lists[0]
print(sheet_name.title)