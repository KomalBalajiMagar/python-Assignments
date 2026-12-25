
No = int(input("Enter number:,"))
rev = 0

while No > 0:
    rev = rev *10+No%10
    No //=10

print("Reverse:",rev)
