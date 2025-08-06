import pandas

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
nato_alphabet = { row.letter : row.code for (_, row) in pandas.read_csv("./nato_phonetic_alphabet.csv").iterrows() }

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
user_word = input("Enter your word: ")
phonetic_code_list = [nato_alphabet[letter.upper()] for letter in user_word]
print(phonetic_code_list)