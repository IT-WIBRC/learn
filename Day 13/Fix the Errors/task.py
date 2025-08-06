try:
    age = int(input("How old are you?"))
except ValueError:
    print("You have provided a wrong input, try again with a numerical number like 20")
    age = int(input("How old are you?"))

if age > 18:
    print(f"You can drive at age {age}.")
