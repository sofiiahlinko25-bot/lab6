import os
import subprocess
import sys
import unittest
from generator import sort_employees
from models import (
    Employee,
    FixedSalaryEmployee,
    FopHourlyEmployee,
    HourlyEmployee,
    SelfEmployedDeveloper,
)


class TestEmployees(unittest.TestCase):
    def test_cannot_instantiate_abstract_base(self):
        with self.assertRaises(TypeError):
            Employee("1234567890", "Іваненко", "Іван")

    def test_hourly_employee(self):
        emp = HourlyEmployee("1111111111", "Коваленко", "Олег", hourly_rate=500)
        self.assertEqual(emp.calculate_salary(), 83200.0)
        self.assertEqual(emp.calculate_taxes(), 16224.0)

    def test_fixed_salary_employee(self):
        emp = FixedSalaryEmployee("2222222222", "Бондаренко", "Анна", monthly_rate=100000)
        self.assertEqual(emp.calculate_salary(), 100000.0)
        self.assertEqual(emp.calculate_taxes(), 19500.0)

    def test_fop_hourly_employee(self):
        emp = FopHourlyEmployee(
            "3333333333", "Шевченко", "Тарас", hourly_rate=500, fop_group=3
        )
        self.assertEqual(emp.calculate_salary(), 91520.0)
        self.assertEqual(emp.calculate_taxes(), 6336.0)

    def test_self_employed_developer(self):
        emp = SelfEmployedDeveloper(
            "4444444444", "Мельник", "Ірина", rate_per_line=10.0, lines_written=5000
        )
        self.assertEqual(emp.calculate_salary(), 50000.0)
        self.assertEqual(emp.calculate_taxes(), 11510.0)

    def test_sorting_order(self):
        e1 = FixedSalaryEmployee("1", "Яковенко", "А", 50000)
        e2 = FixedSalaryEmployee("2", "Андрієнко", "Б", 50000)
        e3 = FixedSalaryEmployee("3", "Петренко", "В", 80000)

        sorted_list = sort_employees([e1, e2, e3])
        self.assertEqual(
            [e.last_name for e in sorted_list], ["Петренко", "Андрієнко", "Яковенко"]
        )


class TestCLI(unittest.TestCase):
    def test_cli_list_command(self):
        exit_code = subprocess.call(
            [sys.executable, "cli.py", "--count", "5", "--seed", "1", "list"],
            stdout=subprocess.DEVNULL,
        )
        self.assertEqual(exit_code, 0)

    def test_cli_filter_fop_command(self):
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"

        result = subprocess.run(
            [
                sys.executable,
                "cli.py",
                "--count",
                "30",
                "--seed",
                "42",
                "filter-fop",
                "--group",
                "3",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("ФОП 3 гр.", result.stdout)


if __name__ == "__main__":
    unittest.main()