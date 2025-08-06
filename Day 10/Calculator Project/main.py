import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

# def display_operations():
#     operations = "+-*/"
#     for operation in operations:
#         print(operation)
#
# def display_result(first_number, second_number, operation, operation_result):
#     print(f"{first_number} {operation} {second_number} = {operation_result}")
#
# should_continue = True
# result = ""
# while should_continue:
#     if result != "":
#         number = float(result)
#     else:
#         print(art.logo)
#         number = float(input("What is the first number?: "))
#
#     display_operations()
#     operation_picked = input("Pick an operation: ")
#
#     next_number = float(input("What is the next number?: "))
#     if operation_picked == "+":
#         result = str(add(number, next_number))
#         display_result(number, next_number, operation_picked, result)
#     elif operation_picked == "-":
#         result = str(subtract(number, next_number))
#         display_result(number, next_number, operation_picked, result)
#     elif operation_picked == "/":
#         result = str(divide(number, next_number))
#         display_result(number, next_number, operation_picked, result)
#     elif operation_picked == "*":
#         result = str(multiply(number, next_number))
#         display_result(number, next_number, operation_picked, result)
#     else:
#         print(f"The operation {operation_picked} is not among our choice!!")
#
#     continue_computation = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start  a new calculation: ").lower()
#     if continue_computation == 'n':
#         result = ""
#         print("\n" * 20)

# Her solution
def calculator():
    print(art.logo)
    should_accumulate = True
    num1 = float(input("What is the first number?: "))

    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Pick an operation: ")
        num2 = float(input("What is the next number?: "))
        answer = operations[operation_symbol](num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")

        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ")

        if choice == "y":
            num1 = answer
        else:
            should_accumulate = False
            print("\n" * 20)
            calculator()


calculator()