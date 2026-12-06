def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("Input cannot be empty. Please try again.")


def get_positive_float_input(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value >= 0:
                return value
        
                print("Input must be a positive number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")



def calculate_paye(gross_pay):
# Adjust gross pay thresholds here if your rubric specifies exacct Ksh brackets
    if gross_pay <= 24000:
        rate = 0.00
        bracket_label = "0%"
    elif gross_pay <= 32333:
        rate = 0.04
        bracket_label = "4%"
    elif gross_pay <= 50000:
        rate = 0.05
        bracket_label = "5%"
    else:
        rate = 0.06
        bracket_label = "6%"



    paye = gross_pay * rate



    return paye, bracket_label


def main() -> None:
    print("=== NET-SALARY CALCULATOR ===\n")

    payroll_number = get_non_empty_input("Enter Payroll Number: ")
    name = get_non_empty_input("Enter Name Full Name: ")
    gender = get_non_empty_input("Enter Gender (M/F): ")
    department = get_non_empty_input("Enter Department: ")
    basic_salary = get_positive_float_input("Enter Basic Salary (Ksh): ")

    house_allowance = 6500.0
    medical_allowance = 5500.0
    gross_pay = basic_salary + house_allowance + medical_allowance

    paye, paye_rate_label = calculate_paye(gross_pay)

    nhif = gross_pay * 0.02
    nssf = gross_pay * 0.03

    total_deductions = paye + nhif + nssf
    net_pay = gross_pay - total_deductions


    print("\n" + "=" * 48)
    print("      EMPLOYEE SALARY BREAKDOWN")
    print("=" * 48)
    print(f"Payroll Number     : {payroll_number}")
    print(f"Name               : {name}")
    print(f"Gender             : {gender}")
    print(f"Department         : {department}")
    print("=" * 48)
    print(f"Basic Salary       : Ksh {basic_salary:.2f}")
    print(f"House Allowance    : Ksh {house_allowance:.2f}")
    print(f"Medical Allowance  : Ksh {medical_allowance:.2f}")
    print(f"Gross Pay          : Ksh {gross_pay:.2f}")
    print("=" * 48)
    print(f"PAYE (Pay As You Earn): Ksh {paye:.2f} at a rate of {paye_rate_label}")
    print(f"NHIF:              Ksh {nhif:.2f}")
    print(f"NSSF:              Ksh {nssf:.2f}")
    print(f"Total Deductions:  Ksh {total_deductions:,.2f}")
    print("=" * 48)
    print(f"Net Pay:           Ksh {net_pay:.2f}")
    print("=" * 48)

if __name__ == "__main__":
    main()