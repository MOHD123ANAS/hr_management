import frappe
from frappe.utils import add_days, nowdate, getdate

def update_employment_type_daily():
    
   
    employees = frappe.get_all(
        "Employee",
        filters={"status": "Active", "employment_type": "Probation"},
        fields=["name", "date_of_joining"]
    )

    if not employees:
        return

    leave_type = frappe.get_all(
        "Leave Type",
        filters={"leave_type_name": "Casual Leave"},
        fields=["name", "applicable_after"],
        limit=1
    )

    if not leave_type or not leave_type[0].applicable_after:
        return

    applicable_after = leave_type[0].applicable_after

    for emp in employees:
        doj_plus_applicable = add_days(emp.date_of_joining, applicable_after)

        if getdate(nowdate()) >= getdate(doj_plus_applicable):
            frappe.db.set_value("Employee", emp.name, "employment_type", "Full-time")
            frappe.db.commit()
            frappe.logger().info(f"Employment type for {emp.name} updated to Full-time")
