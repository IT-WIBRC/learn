import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

randomIndex = random.randint(0, len(friends) - 1)
print(friends[randomIndex])

# second method
print(random.choice(friends))
