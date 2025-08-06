import os

#Letter
BASE_LETTER_PATH = "./Input/Letters/starting_letter.txt"
PLACEHOLDER = "[name]"

# Invited names
INVITED_NAMES_PATH = "./Input/Names/invited_names.txt"

# Destination
BASE_READY_TO_SEND_PATH = "./Output/ReadyToSend/"
BASE_READY_TO_SEND_EXT = ".txt"

with open(BASE_LETTER_PATH) as letter_file:
    contents = letter_file.read()

with open(INVITED_NAMES_PATH) as names_file:
    invited_names = names_file.readlines() # Return all lines in the file as a list where each line is an item in the list object:
    # for each name in invited_names.txt
    for name in invited_names:
        stripped_name = name.strip()  # Remove space at the beginning and the end of the string
        # Replace all the `[name]` placeholder with the actual name.
        new_letter = contents.replace(PLACEHOLDER, stripped_name)

        # Save the letters in the folder "ReadyToSend".
        letter_path = os.path.join(BASE_READY_TO_SEND_PATH, f"letter_for_{name}" + BASE_READY_TO_SEND_EXT)
        with open(letter_path, "w") as letter_new_path:
            letter_new_path.write(new_letter)



#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp
            #Hint4: This article will help you: https://from-locals.com/python-save-file-at-new-dir/