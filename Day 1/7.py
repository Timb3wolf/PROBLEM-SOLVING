#7. Rotate the word ELEPHANT
string = "ELEPHANT"
for i in range(len(string)):
    rotated_string=string[i:] + string[:i]
    print(rotated_string)