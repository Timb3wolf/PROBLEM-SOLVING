#Check whether two messages are anagrams
message1 = input("Enter the first message: ").replace(" ", "").lower()
message2 = input("Enter the second message: ").replace(" ", "").lower()

if sorted(message1) == sorted(message2):
    print("The messages are anagrams.")
else:
    print("The messages are not anagrams.")