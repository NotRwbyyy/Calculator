import os
import datetime as dt

FILE = "Calculator.txt"

def clock()-> str: 
    return dt.datetime.now().strftime("%m-%d-%Y %H:%M")

def save(num1, operator, num2, result):
    with open(FILE, "a") as file:
        file.write(f'{clock()} - {num1} {operator} {num2} = {round(result, 2)}\n')
        print("Your entry has been saved.\n")

def view():
    with open(FILE, "r") as file:
        contents = file.read()
        print(contents)
        
def calc():
    while True:
        operator = input('Please enter an operator you would like to use for your equation (+ - * /): ')
    
        if operator not in ["+", "-", "*", "/"]:
            print("That is not a valid operator. Try again\n")
            continue
    
        try:
            num1 = float(input('Please enter the 1st number: '))
            num2 = float(input('Please enter the 2nd number: '))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2 
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                try:
                    result = num1 / num2
                    print("Result:", round(result, 2))
                except ZeroDivisionError:
                    print(f'Error: {num2} cannot be zero')
            save(num1, operator, num2, result)
    
        
        except ValueError:
            print("Error: Please enter numbers only.\n")
            continue
        
        again = input("Would you like to enter another calculation? (yes/no): ").lower()
        if again != "yes":
            print("Exiting calculator. Goodbye.\n")
            break

def menu():
    while True:
        print("1) Open calculator.")
        print("2) View the calculator history.")
        print("3) To exit the calculator.")

        choice = input("Choose an option: ")
        print()

        if choice == "1":
            calc()
        elif choice == "2":
            view()
        elif choice == "3":
            print("Goodbye!")
            break

if __name__ == "__main__":
    menu()


