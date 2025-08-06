# Always close the file to release the resources used to work with it
file  = open("test.txt")
contents = file.read()
print(contents)
file.close()

# This way will manage by itself the file closure
# Mode
    # r: the default mode making the writing impossible
    # w: write mode. If write something, it will replace the content if the file with the new one.
        # If the file we try to open does not exist, it will be create
    # a: for append. Using this, the content we try to add will be added to the file at the end. This will not create a file if it does not exist
with open("test.txt", mode="a") as file:
    file.write("\nThis is a new line")