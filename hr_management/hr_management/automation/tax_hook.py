import frappe
from frappe.utils import getdate, formatdate

def apply_employee_declarations(doc, method):
    

    if not doc.employee or not doc.start_date:
        return

   
    fy = frappe.db.get_value(
        "Fiscal Year",
        {
            "year_start_date": ["<=", doc.start_date],
            "year_end_date": [">=", doc.start_date]
        },
        "name"
    )

    if not fy:
        return

    
    declaration = frappe.get_all(
        "Employee Investment Declaration",
        filters={"employee": doc.employee, "financial_year": fy, "docstatus": 1},
        fields=["name"],
        order_by="creation desc",
        limit=1
    )

    if not declaration:
        return

    
    declaration_doc = frappe.get_doc("Employee Investment Declaration", declaration[0].name)

    
    current_month = getdate(doc.start_date).strftime("%b").upper()  

    
    monthly_exemption = 0
    for row in declaration_doc.monthly_break_down:
        if row.month.upper() == current_month:
            monthly_exemption = row.amount
            break

    
    taxable_income = (doc.gross_pay or 0) - monthly_exemption
    if taxable_income < 0:
        taxable_income = 0

    
    doc.set("adjusted_taxable_income", taxable_income)
