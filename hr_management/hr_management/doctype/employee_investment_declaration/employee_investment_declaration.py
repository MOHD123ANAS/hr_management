import frappe
from frappe.model.document import Document

class EmployeeInvestmentDeclaration(Document):
    def before_save(self):
        
        self.total_declared = sum([
            self.section_80c or 0,
            self.section_80d or 0,
            self.other_exemptions or 0
        ])

        
        months = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN",
                  "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
        monthly_amount = round(self.total_declared / 12, 2)

        self.set("monthly_break_down", [])
        remaining = self.total_declared
        for i, month in enumerate(months):
            if i == len(months) - 1:
                amount = remaining
            else:
                amount = monthly_amount
                remaining -= monthly_amount

            self.append("monthly_break_down", {
                "month": month,
                "amount": amount
            })
