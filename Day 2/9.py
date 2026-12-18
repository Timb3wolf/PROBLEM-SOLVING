#Rank words by frequency
message = input("Enter the message: ").lower()
for char in message:
    if not char.isalnum() and char != " ":
        message = message.replace(char, "")
word_count = {}
for word in message.split():
    word_count[word] = word_count.get(word, 0) + 1
print(word_count.items())
#sorted_words = sorted(word_count.items(),key=x[1], reverse=True)
#print(sorted_words)
#print("Words ranked by frequency:")
#for word, count in sorted_words:
#    print(f"{word}: {count}")
