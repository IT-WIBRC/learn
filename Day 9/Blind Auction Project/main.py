import art
print(art.logo)

# TODO-2: Save data into dictionary {name: price}
bid_dict = {}
# TODO-1: Ask the user for input
another_bidder = True
while another_bidder:
    name = input("What is your name?: ")
    bid_dict[name] = 0
    # TODO-3: Whether if new bids need to be added
    price = int(input("What is your bid?: $"))
    bid_dict[name] = price

    bid = input("Are there any other bidders? Type 'yes or 'no'.\n").lower()
    if bid == "yes":
        print("\n" * 20)
    else:
        another_bidder = False

# TODO-4: Compare bids in dictionary
name_higher_bidder = ""
price_higher_bidder = 0
for name in bid_dict:
    if bid_dict[name] > price_higher_bidder:
        name_higher_bidder = name
        price_higher_bidder = bid_dict[name]

print(f"The winner is {name_higher_bidder} with a bid of ${price_higher_bidder}")

