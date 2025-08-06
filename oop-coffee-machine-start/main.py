from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine


coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
is_on = True
while is_on:
    print("****You can make a report with 'report' and stop the program with 'off'.****")
    menu = Menu()
    user_choice = input(f"What would you like? ({menu.get_items()}): ").lower()

    if user_choice == "report":
        coffee_maker.report()
        money_machine.report()
    elif user_choice == "off":
            is_on = False
            print("Goodbye!")
    else:
        drink = menu.find_drink(user_choice)
        if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
            coffee_maker.make_coffee(drink)

    print("\n")