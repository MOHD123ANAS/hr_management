import frappe

def update_income_tax_slab_field():
    field = frappe.db.get_value(
        "DocField",
        {"parent": "Salary Structure Assignment", "fieldname": "income_tax_slab"},
        "name"
    )

    if field:
        df = frappe.get_doc("DocField", field)
        df.fieldtype = "Data"
        df.fetch_from = "employee.income_tax_slab"
        df.read_only = 1
        df.save()
        frappe.db.commit()
        frappe.clear_cache()
        frappe.msgprint("Updated income_tax_slab field in Salary Structure Assignment ✅")
    else:
        frappe.msgprint("income_tax_slab field not found in Salary Structure Assignment ❌")
