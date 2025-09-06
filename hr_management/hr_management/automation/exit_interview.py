import frappe
from frappe.utils.pdf import get_pdf
from frappe.utils import nowdate

@frappe.whitelist()
def handle_exit_interview(doc, method=None):

    if doc.status == "Completed" and doc.employee_status == "Exit Confirmed":

        if doc.employee:
            employee = frappe.get_doc("Employee", doc.employee)
            if employee.status != "Left":
                employee.status = "Left"
                employee.relieving_date = doc.relieving_date or nowdate()
                employee.save(ignore_permissions=True)
                frappe.db.commit()

        
        pdf_content = get_pdf(frappe.get_print("Exit Interview", doc.name, print_format="Experience Letter"))

       
        if doc.email:
            frappe.sendmail(
                recipients=[doc.email],
                subject="Your Experience Letter",
                message=f"Dear {doc.employee_name},<br><br>Please find attached your Experience Letter.<br><br>Regards,<br>HR Team",
                attachments=[{
                    "fname": f"Experience_Letter_{doc.employee}.pdf",
                    "fcontent": pdf_content
                }]
            )
