bmi = 84 / 1.65 ** 2

# The `round()` function is ued to round a number to the highest digit when the number after the `.` is >=5
# and to the lowest digit when < 5. Ex. 5.5 --> 6 and 3.49 --> 3
# This can be altered with the second parameter `ndigits` which specify the number of digit to save after the `.`

# int(): is calling flooring a number

#f-strings
# This is useful when we want to include some variables inside a string without the need to add a bunch of `+` each time

score = 19
is_winning = True
print(f"Your score is now {score} and you have almost { 'won' if is_winning else 'lose' }")