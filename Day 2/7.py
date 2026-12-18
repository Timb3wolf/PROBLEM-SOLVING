#Replace each consecutive run of identical characters with the character followed by the run length.
message = input("Enter the message: ")
compressed_message = ""
i = 0
while i < len(message):
    count = 1
    while i + 1 < len(message) and message[i] == message[i + 1]:
        count += 1
        i += 1
    compressed_message += message[i] + str(count)
    i+=1
print("Compressed message:", compressed_message)