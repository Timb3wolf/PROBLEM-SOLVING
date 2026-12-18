#Find the first non-repeating character
message = input("Enter the message: ")
char_count = {}
for char in message:
    if message.count(char) == 1:
        print(char)
        break
else:
    print("No non-repeating character found.")