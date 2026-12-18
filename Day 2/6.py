#Check for a palindrome phrase
string = input("Enter a string: ").replace(" ", "").lower()
for char in string:
    if not char.isalnum():
        string = string.replace(char, "")
if string == string[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")