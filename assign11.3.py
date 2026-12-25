
No = int(input("Enter number:,"))
count = 0

while No > 0:
    count +=1
    No //= 10

    print("Count of digits:",count)