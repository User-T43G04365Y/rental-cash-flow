from openpyxl import load_workbook

from calculations import monthly_cash_flow

workbook = load_workbook("property_inputs.xlsx")
sheet = workbook["Inputs"]


rent_text = sheet["B1"].value
rent = float(rent_text)

expenses_text = sheet["B2"].value
expenses = float(expenses_text)

debt_text = sheet["B3"].value
debt = float(debt_text)

result = monthly_cash_flow(rent, expenses, debt)
print(f"Monthly Cash Flow: ${result:,.2f}")
