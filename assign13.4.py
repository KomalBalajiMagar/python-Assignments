#Binary equivalent of a Number

No = int(input("Enter number: "))
Binary = ""

while No > 0:
    Rem = No % 2
    Binary = str(Rem) + Binary
    No = No // 2

print("Binary:", Binary)