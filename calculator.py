# build a simple calculator that ask for two input and the operator


def calculate():
    continue_calculation = True

    while continue_calculation:
        try:
            #Get the first number from the user
            first_number = float(input("Enter your first number: "))

            #Get the operator from the user
            operator = input("Enter your operator: ")

            #Get second number from user
            second_number = float(input("Enter your second number: "))

            #Calculation
            if operator == "+":
                result = float(first_number + second_number)
            elif operator == "-":
                result = float(first_number - second_number)
            elif operator == "*":
                result = float(first_number * second_number)
            elif operator == "/":
                if second_number != 0:
                    result = float(first_number / second_number)
                else:
                    print("Error! Division by zero.")
                    continue
            else:
                print("Invalid operator")

            print(f"= {result}")

            choice = input("continue? (y/n): ").lower()
            if choice == "n":
                continue_calculation = False
                print("calculator has stop")
            else:
                continue_calculation = True

        except ValueError:
            print("Invalid input. Please enter numeric values.")

calculate()