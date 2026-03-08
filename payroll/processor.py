from typing import List
from .models import Employee, EmployeeType, PaySlip


class PayrollProcessor:
    MAX_PART_TIME_HOURS = 120

    @staticmethod
    def calculate_gross_pay(employee: Employee, hours_or_days: float) -> float:
        if employee.employee_type == EmployeeType.FULL_TIME:
            gross = employee.pay_rate
        elif employee.employee_type == EmployeeType.PART_TIME:
            hours = min(hours_or_days, PayrollProcessor.MAX_PART_TIME_HOURS)
            gross = employee.pay_rate * hours
        elif employee.employee_type == EmployeeType.CONTRACTOR:
            gross = employee.pay_rate * hours_or_days
        else:
            raise ValueError("Unknown employee type")
        return round(gross, 2)

    @staticmethod
    def calculate_tax(gross_pay: float) -> float:
        # tax brackets:
        # 0% for first 1000
        # 10% for 1001-3000
        # 20% for 3001-5000
        # 30% above 5000
        remainder = gross_pay
        tax = 0.0
        brackets = [1000, 2000, 2000]  # increments
        rates = [0.0, 0.10, 0.20, 0.30]

        # first 1000
        if remainder <= 1000:
            return 0.0
        remainder -= 1000
        # second bracket
        if remainder <= 2000:
            tax += remainder * rates[1]
            return round(tax, 2)
        tax += 2000 * rates[1]
        remainder -= 2000
        # third bracket
        if remainder <= 2000:
            tax += remainder * rates[2]
            return round(tax, 2)
        tax += 2000 * rates[2]
        remainder -= 2000
        # remaining above 5000
        tax += remainder * rates[3]
        return round(tax, 2)

    @staticmethod
    def calculate_deductions(employee: Employee, gross_pay: float) -> dict:
        deductions = {}
        # health insurance : $150 flat only for full time
        if employee.employee_type == EmployeeType.FULL_TIME:
            deductions["health_insurance"] = 150.00
        # retirement contribution: 5% optional
        if employee.has_retirement:
            deductions["retirement"] = round(gross_pay * 0.05, 2)
        # union dues
        if employee.is_union_member:
            deductions["union_dues"] = 50.00
        return deductions

    @staticmethod
    def generate_pay_slip(employee: Employee, hours_or_days: float) -> PaySlip:
        gross = PayrollProcessor.calculate_gross_pay(employee, hours_or_days)
        tax = PayrollProcessor.calculate_tax(gross)
        deductions = PayrollProcessor.calculate_deductions(employee, gross)
        total_deductions = sum(deductions.values())
        net = round(gross - tax - total_deductions, 2)
        slip = PaySlip(employee=employee, gross_pay=gross, tax_amount=tax, deductions=deductions, net_pay=net)
        return slip

    @staticmethod
    def process_monthly_payroll(employee_list: List[Employee], hours_days_map: dict) -> List[PaySlip]:
        """hours_days_map should map employee.id to hours or days worked."""
        slips = []
        for emp in employee_list:
            hrs = hours_days_map.get(emp.id, 0)
            slip = PayrollProcessor.generate_pay_slip(emp, hrs)
            slips.append(slip)
        return slips
