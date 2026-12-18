#Find a substring in a message
message=input("Enter the message: ")
substring=input("Enter the substring to find: ")
a=message.find(substring)
if a==-1:
    print(a)
else:
    print(a+1)