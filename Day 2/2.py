#Remove whitespace at the beginning and end of a message, and replace each run of whitespace inside it with one
#ordinary space.
message = input(" Enter the message: ")
message = message.strip()
message = " ".join(message.split())
print(message)