# Optional parameters
def optional_fun(a, b=2, c=6, d=8):
    return a + b + c + d

optional_fun(4) #20
optional_fun(a=4, d=10) #22

# Unlimited arguments
def add(*args):
    # args will be a tuple
    return sum(args)

print(add(4, 6, 8, 10, 18, 79))

# Unlimited Keyword arguments
def calculate(**kwargs):
    print(kwargs) # Dictionary

calculate(add=4, multiply=10)


def all_aboard(a, *args, **kw):
    print(a, args, kw)


all_aboard(4, 7, 3, 0, x=10, y=64) # 4 (7, 3, 0) {'x': 10, 'y': 64}