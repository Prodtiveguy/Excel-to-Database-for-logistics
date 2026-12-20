from openpyxl import load_workbook

workbook = load_workbook("sample_orders.xlsx")
sheet = workbook.active

print(workbook.sheetnames)
print(sheet.title, sheet.dimensions)

for row in sheet.iter_rows(min_row=2, values_only=True):
    print(row)
