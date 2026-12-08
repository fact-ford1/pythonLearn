#Functions Mini Project Employee Salary Calculator
def employee_salary_calculator():

    name  = input("Enter employee name: ").strip().title()

    salary = float(input("Enter employee salary: "))

    allowance = float(input("Enter employee allowance: "))

    def gross_salary(total_amount, additional):
        return total_amount + additional

    gross_salary = gross_salary(salary, allowance)

    def percent_of_gross_salary(value):
        return (5.0 / 100) * value

    percent_of_gross_salary = percent_of_gross_salary(gross_salary)

    def net_salary(percent, pay):
        return pay - percent
    net_salary = net_salary(percent_of_gross_salary, gross_salary)

    print("=" * 10 +"SALARY REPORT" + "=" * 10)
    print(f"Employee Name: {name}\n")
    print(f"Basic Salary: Ghc {salary:,.2f}")
    print(f"Allowance: Ghc {allowance:,.2f}")
    print(f"Gross: Ghc {gross_salary:,.2f}")
    print(f"Deduction 5%: Ghc {percent_of_gross_salary:,.2f}\n")

    print(f"Net Salary: {net_salary:,.2f}")
    print("=" * 32)
employee_salary_calculator()