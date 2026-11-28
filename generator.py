import random
from faker import Faker
from models import (
    Employee,
    FixedSalaryEmployee,
    FopHourlyEmployee,
    HourlyEmployee,
    SelfEmployedDeveloper,
)

fake = Faker("uk_UA")


def generate_employees(count: int = 12, seed: int | None = None) -> list[Employee]:
    """Генерує випадковий список працівників різних типів."""
    if seed is not None:
        random.seed(seed)
        Faker.seed(seed)

    employees: list[Employee] = []
    for _ in range(count):
        tax_id = str(random.randint(1000000000, 9999999999))
        last_name = fake.last_name()
        first_name = fake.first_name()
        emp_type = random.choice(["hourly", "fixed", "fop", "self_employed"])

        if emp_type == "hourly":
            rate = random.randint(250, 800)
            employees.append(HourlyEmployee(tax_id, last_name, first_name, rate))
        elif emp_type == "fixed":
            salary = random.randint(40000, 140000)
            employees.append(FixedSalaryEmployee(tax_id, last_name, first_name, salary))
        elif emp_type == "fop":
            rate = random.randint(300, 900)
            group = random.choice([2, 3])
            employees.append(
                FopHourlyEmployee(tax_id, last_name, first_name, rate, fop_group=group)
            )
        else:
            rate_per_line = round(random.uniform(5.0, 20.0), 2)
            lines = random.randint(2000, 8000)
            employees.append(
                SelfEmployedDeveloper(
                    tax_id, last_name, first_name, rate_per_line, lines
                )
            )

    return employees


def sort_employees(employees: list[Employee]) -> list[Employee]:
    """Сортує за зменшенням ЗП, а при співпадінні — за алфавітом по прізвищу."""
    return sorted(
        employees,
        key=lambda emp: (-emp.calculate_salary(), emp.last_name.lower()),
    )