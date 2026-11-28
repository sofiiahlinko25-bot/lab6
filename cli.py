import argparse
from generator import generate_employees, sort_employees
from models import Employee, FopHourlyEmployee


def print_employees(employees: list[Employee]) -> None:
    if not employees:
        print("Працівників за вказаними критеріями не знайдено.")
        return

    print(f"{'ІПН':<12} | {'Прізвище':<15} | {'Зарплата':>10} | {'Податки':>10} | Деталі")
    print("-" * 72)
    for emp in employees:
        extra = f"ФОП {emp.fop_group} гр." if isinstance(emp, FopHourlyEmployee) else emp.role_name
        print(
            f"{emp.tax_id:<12} | {emp.last_name:<15} | "
            f"{emp.calculate_salary():>10.2f} | {emp.calculate_taxes():>10.2f} | {extra}"
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI для обліку зарплат та податків працівників ІТ-підприємства"
    )
    parser.add_argument(
        "--count", type=int, default=15, help="Кількість згенерованих працівників"
    )
    parser.add_argument(
        "--seed", type=int, default=42, help="Seed для відтворюваної генерації"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Команда 1: вивести всіх працівників
    subparsers.add_parser("list", help="Вивести всіх працівників (відсортованих за ЗП)")

    # Команда 2: фільтрація ФОП
    fop_parser = subparsers.add_parser(
        "filter-fop", help="Фільтрація ФОП за групою, доходом або податками"
    )
    fop_parser.add_argument("--group", type=int, choices=[1, 2, 3], help="Група ФОП")
    fop_parser.add_argument("--min-income", type=float, help="Мінімальний дохід")
    fop_parser.add_argument("--max-income", type=float, help="Максимальний дохід")
    fop_parser.add_argument("--min-tax", type=float, help="Мінімальна сума податків")
    fop_parser.add_argument("--max-tax", type=float, help="Максимальна сума податків")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    employees = sort_employees(generate_employees(count=args.count, seed=args.seed))

    if args.command == "list":
        print_employees(employees)
    elif args.command == "filter-fop":
        fops = [emp for emp in employees if isinstance(emp, FopHourlyEmployee)]

        if args.group is not None:
            fops = [f for f in fops if f.fop_group == args.group]
        if args.min_income is not None:
            fops = [f for f in fops if f.calculate_salary() >= args.min_income]
        if args.max_income is not None:
            fops = [f for f in fops if f.calculate_salary() <= args.max_income]
        if args.min_tax is not None:
            fops = [f for f in fops if f.calculate_taxes() >= args.min_tax]
        if args.max_tax is not None:
            fops = [f for f in fops if f.calculate_taxes() <= args.max_tax]

        print_employees(fops)


if __name__ == "__main__":
    main()