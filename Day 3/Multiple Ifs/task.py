print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("This make $5.")
    elif age <= 18:
        bill = 7
        print("This make $7.")
    else:
        bill = 12
        print("This make $12.")

    want_a_photo = input("Do you wan to take a photo? Type y for Yes and n for No ")
    if want_a_photo == "y":
        bill += 3

    print(f"Your final bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")
