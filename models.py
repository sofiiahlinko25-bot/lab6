from abc import ABC, abstractmethod


class Employee(ABC):
    """Базовий абстрактний клас працівника ІТ-підприємства."""

    def __init__(self, tax_id: str, last_name: str, first_name: str) -> None:
        self.tax_id = tax_id
        self.last_name = last_name
        self.first_name = first_name

    @abstractmethod
    def calculate_salary(self) -> float:
        """Обчислення середньомісячної заробітної плати."""
        pass

    @abstractmethod
    def calculate_taxes(self) -> float:
        """Обчислення сумарних податків за місяць."""
        pass

    @property
    def role_name(self) -> str:
        return self.__class__.__name__

    def __repr__(self) -> str:
        return (
            f"{self.tax_id} | {self.last_name:<15} | {self.role_name:<22} | "
            f"ЗП: {self.calculate_salary():>9.2f} | Податки: {self.calculate_taxes():>8.2f}"
        )


class HourlyEmployee(Employee):
    """Працівник з погодинною оплатою (штат)."""

    def __init__(
        self,
        tax_id: str,
        last_name: str,
        first_name: str,
        hourly_rate: float,
        hours_worked: float | None = None,
    ) -> None:
        super().__init__(tax_id, last_name, first_name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        if self.hours_worked is not None:
            return round(self.hours_worked * self.hourly_rate, 2)
        return round(20.8 * 8 * self.hourly_rate, 2)

    def calculate_taxes(self) -> float:
        salary = self.calculate_salary()
        pdfo = salary * 0.18
        vz = salary * 0.015
        return round(pdfo + vz, 2)


class FixedSalaryEmployee(Employee):
    """Працівник з фіксованою місячною ставкою."""

    def __init__(
        self, tax_id: str, last_name: str, first_name: str, monthly_rate: float
    ) -> None:
        super().__init__(tax_id, last_name, first_name)
        self.monthly_rate = monthly_rate

    def calculate_salary(self) -> float:
        return round(float(self.monthly_rate), 2)

    def calculate_taxes(self) -> float:
        salary = self.calculate_salary()
        pdfo = salary * 0.18
        vz = salary * 0.015
        return round(pdfo + vz, 2)


class FopHourlyEmployee(Employee):
    """Погодинник, оформлений як ФОП."""

    ESV_MONTHLY = 1760.0

    def __init__(
        self,
        tax_id: str,
        last_name: str,
        first_name: str,
        hourly_rate: float,
        fop_group: int = 3,
        hours_worked: float | None = None,
    ) -> None:
        super().__init__(tax_id, last_name, first_name)
        self.hourly_rate = hourly_rate
        self.fop_group = fop_group
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        hours = self.hours_worked if self.hours_worked is not None else (20.8 * 8)
        base_salary = hours * self.hourly_rate
        return round(base_salary * 1.10, 2)

    def calculate_taxes(self) -> float:
        salary = self.calculate_salary()
        single_tax = salary * 0.05  # ЄП 5%
        return round(single_tax + self.ESV_MONTHLY, 2)


class SelfEmployedDeveloper(Employee):
    """Самозайнята особа за ЦПД (оплата за кількість рядків коду)."""

    ESV_MONTHLY = 1760.0

    def __init__(
        self,
        tax_id: str,
        last_name: str,
        first_name: str,
        rate_per_line: float,
        lines_written: int,
    ) -> None:
        super().__init__(tax_id, last_name, first_name)
        self.rate_per_line = rate_per_line
        self.lines_written = lines_written

    def calculate_salary(self) -> float:
        return round(self.rate_per_line * self.lines_written, 2)

    def calculate_taxes(self) -> float:
        salary = self.calculate_salary()
        pdfo = salary * 0.18
        vz = salary * 0.015
        return round(pdfo + vz + self.ESV_MONTHLY, 2)