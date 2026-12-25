
def checkPrime(No):
    count = 0
    for i in range(2,No):
        if No % i ==0:
            count = count + 1

    if count == 0:
        print("prime number")
    else:
        print("Not prime number")
checkPrime(11)

