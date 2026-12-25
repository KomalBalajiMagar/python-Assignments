
No = int(input("Enter number:"))
temp = No
rev = 0

while No > 0:
    rev = rev * 10 + No % 10
    No = No //10
    if temp == rev:
        print("palindrome")
    else:
        print("not palindrome")