#Censor blocked words
message = input("Enter the message: ").lower()
block_word = input("Enter the blocked word: ").lower()
for char in message.split():
    if char.lower() == block_word.lower():
        message = message.replace(block_word, '[CENSORED]')
print("Censored message:", message)