from payroll.models import Employee, EmployeeType
from payroll.processor import PayrollProcessor


def run_demo():
    # create at least six employees covering combinations
    employees = [
        Employee(1, "Alice", EmployeeType.FULL_TIME, pay_rate=4000.00, is_union_member=False, has_retirement=True),
        Employee(2, "Bob", EmployeeType.FULL_TIME, pay_rate=2500.00, is_union_member=True, has_retirement=False),
        Employee(3, "Charlie", EmployeeType.PART_TIME, pay_rate=20.00, is_union_member=False, has_retirement=False),
        Employee(4, "Diana", EmployeeType.PART_TIME, pay_rate=15.50, is_union_member=True, has_retirement=True),
        Employee(5, "Evan", EmployeeType.CONTRACTOR, pay_rate=200.00, is_union_member=False, has_retirement=False),
        Employee(6, "Fiona", EmployeeType.CONTRACTOR, pay_rate=150.00, is_union_member=True, has_retirement=True),
    ]

    # hours or days map
    # build a map from employee id to hours/days worked
    hours_days = {
        employees[0].id: 0,  # full time doesn't use this value, pay_rate fixed
        employees[1].id: 0,
        employees[2].id: 100,  # part-time hours
        employees[3].id: 130,  # above cap should be trimmed to 120
        employees[4].id: 15,   # days
        employees[5].id: 20,
    }

    slips = PayrollProcessor.process_monthly_payroll(employees, hours_days)

    for slip in slips:
        emp = slip.employee
        print(f"--- PaySlip for {emp.name} (ID {emp.id}) ---")
        print(f"Employee Type: {emp.employee_type.value}")
        print(f"Gross Pay: ${slip.gross_pay:.2f}")
        print(f"Tax Amount: ${slip.tax_amount:.2f}")
        print("Deductions:")
        for name, amount in slip.deductions.items():
            print(f"  {name}: ${amount:.2f}")
        print(f"Net Pay: ${slip.net_pay:.2f}\n")


if __name__ == "__main__":
    run_demo()
