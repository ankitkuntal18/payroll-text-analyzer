from dataclasses import dataclass, field
from enum import Enum
from typing import Dict


class EmployeeType(Enum):
    FULL_TIME = "FULL_TIME"
    PART_TIME = "PART_TIME"
    CONTRACTOR = "CONTRACTOR"


@dataclass
class Employee:
    id: int
    name: str
    employee_type: EmployeeType
    pay_rate: float
    is_union_member: bool = False
    has_retirement: bool = False


@dataclass
class PaySlip:
    employee: Employee
    gross_pay: float
    tax_amount: float
    deductions: Dict[str, float] = field(default_factory=dict)
    net_pay: float = 0.0
