from menu import MENU
ACTIONS = ["report", "off"]

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def check_resource_sufficiency(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True

def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    total = int(input("how many quarters?: ")) * 0.25
    total += int(input("how many dimes?: ")) * 0.1
    total += int(input("how many nickles?: ")) * 0.05
    total += int(input("how many pennies?: ")) * 0.01
    return total

def format_report(money_received):
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${money_received}")

def is_enough_money(money_received, order_amount):
    if money_received >= order_amount:
        change = round(money_received - order_amount, 2)
        print(f"Here is ${change} in change.")
        return True
    else:
        print(f"Sorry that's not enough money. Money refunded ${money_received}.")
        return False

def make_coffee(drink_name, order_ingredients):
    """Deduct the required ingredients from the resources."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name} ☕️. Enjoy!")

total_money_received = 0
is_on = True
while is_on:
    print("****You can make a report with 'report' and stop the program with 'off'.****")
    user_order = input("What would you like? (espresso/latte/cappuccino): ").lower()

    if user_order in MENU:
        drink = MENU[user_order]
        print(f"Your order ({user_order}) cost ${drink['cost']}.")

        user_order_ingredients = drink["ingredients"]
        has_enough_resources = check_resource_sufficiency(user_order_ingredients)

        if has_enough_resources:
            payment = process_coins()
            order_cost = drink["cost"]
            if is_enough_money(payment, order_cost):
                make_coffee(user_order, user_order_ingredients)
                total_money_received  += order_cost

    elif user_order in ACTIONS:
        if user_order == "report":
            format_report(total_money_received)
        elif user_order == "off":
            is_on = False
            print("Goodbye!")
    else:
        print(f"''{user_order}'' is not a valid input. Please try again.")

    print("\n")
