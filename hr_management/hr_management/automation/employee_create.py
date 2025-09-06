import frappe
from frappe.utils import nowdate

def create_employee_on_accept(doc, method):
    
    if doc.status != "Accepted":
        return

    
    if frappe.db.exists("Employee", {"personal_email": doc.applicant_email}):
        frappe.throw(f"❌ Employee with email {doc.applicant_email} already exists!")

    
    if frappe.db.exists("Employee", {"job_offer": doc.name}):
        frappe.throw(f"❌ Employee already exists for Job Offer {doc.name}!")

    
    employee = frappe.new_doc("Employee")
    employee.first_name = doc.applicant_name
    employee.personal_email = doc.applicant_email
    employee.email = doc.applicant_email
    employee.company = doc.company
    employee.designation = doc.designation
    employee.job_applicant = doc.job_applicant
    employee.job_offer = doc.name
    employee.status = "Active"

    
    employee.date_of_birth = doc.date_of_birth
    employee.gender = doc.gender

    
    employee.date_of_joining = nowdate()

    employee.insert(ignore_permissions=True)

    frappe.msgprint(
        f"✅ Employee {employee.name} created for Job Offer {doc.name}"
    )
