#Count the letters, digits, whitespace characters, and punctuation marks in a message.
message = input("")
letters = 0
digits = 0
whitespace = 0
punctuation = 0
for char in message:
    if char.isalpha():
        letters += 1
    elif char.isdigit():
        digits += 1
    elif char.isspace():
        whitespace += 1
    else:
        punctuation += 1
print("Letters: ",letters)
print("Digits: ",digits)
print("Whitespace characters: ",whitespace)
print("Punctuation marks: ",punctuation)