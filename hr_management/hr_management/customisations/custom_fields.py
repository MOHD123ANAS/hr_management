import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def create_custom_fields():
    custom_fields = {
        "Job Offer": [
            {
                "fieldname": "date_of_birth",
                "fieldtype": "Date",
                "label": "Date Of Birth",
                "insert_after": "company",
                "in_list_view": 1,
                "reqd": 1,
            },
            {
                "fieldname": "gender",
                "fieldtype": "Select",  
                "label": "Gender",
                "insert_after": "designation",
                "in_list_view": 1,
                "reqd": 1,
                "options": "Male\nFemale",
            },
        ],
        "Employee":[
            {
                "fieldname":"income_tax_slab",
                "fieldtype":"Link",
                "label":"Tax Regime Preference",
                "insert_after":"reports_to",
                "options":"Income Tax Slab"
            }
        ],
        "Salary Slip":[
            {
                "fieldname":"adjusted_taxable_income",
                "fieldtype":"Currency",
                "label":"Adjusted Taxable Income",
                "Read-Only":1,
                "insert_after":"total_deduction"
            }
        ]

    }

    for doctype, fields in custom_fields.items():
        for field in fields:
            if not frappe.db.exists("Custom Field", {"dt": doctype, "fieldname": field["fieldname"]}):
                create_custom_field(doctype, field)

    frappe.db.commit()
    frappe.clear_cache()


def delete_custom_fields():
    custom_fields_to_delete = {
        "Job Offer": ["date_of_birth", "gender"],  
        "Employee":["income_tax_slab"],
        "Salary Slip":["adjusted_taxable_income"]
    }

    for doctype, fields in custom_fields_to_delete.items():
        for field_name in fields:
            if frappe.db.exists("Custom Field", {"dt": doctype, "fieldname": field_name}):
                frappe.delete_doc("Custom Field", f"{doctype}-{field_name}", ignore_missing=True)

    frappe.db.commit()
    frappe.clear_cache()
