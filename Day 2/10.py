#Find the longest substring with no repeated characters
message = input("Enter the message: ")
longest_substring = ""
for i in range(len(message)):
    for j in range(i + 1, len(message) + 1):
        substring = message[i:j]
        if len(substring) == len(set(substring)) and len(substring) > len(longest_substring):
            longest_substring = substring
print("Longest substring with no repeated characters:", longest_substring)