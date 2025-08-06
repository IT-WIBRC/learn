# len(12345)

print(type("Hello")) # `type(value)` will ge the data type of any type (value) passed into the parenthesis
print(type(1234))
print(type(12.34))
print(type(True))

#<class 'str'>: Means a string type
#<class 'int'>: Means an Integer type
#<class 'float'>: Means a floating point type
#<class 'bool'>: Means a boolean type

# Type casting or type conversion
    # int(): use to concert to an integer type
    # float(): use to concert to a float type
    # str(): use to concert to a string type
    # bool(): use to concert to a boolean type


# Exercise
print("Number of letters in your name: " + str(len(input("Enter your name "))))