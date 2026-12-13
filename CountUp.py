def Countup(n):
    if(n == 0):
        return

    Countup(n - 1)
    print(n)


def Safe_Count(n):
    if(n < 0):
        print("SafelyStopped")
        return

    print(n)
    Safe_Count(n - 1)

def fac(n):
    if(n==0 or n ==1):
        return 1

    return n*fac(n - 1)

print("MY COUNTDOWN CHALLENGE : ")
print("1 . choose 1 to countUp")
print("2 . choose 2 to countDown")
print("3 . choose 3 to calculate factorial")

choice = int(input("Enter your Option : "))

if(choice == 1):
    num = int(input("Enter your number : "))
    if(num >= 0):
        Countup(num)

    else:
        print("Enter a Non Negative Integer")

elif(choice == 2):
    num = int(input("Enter your number : "))
    if(num >= 0):
        Safe_Count(num)

    else:
        print("Enter a Non Negative Integer")

elif(choice == 3):
    num = int(input("Enter your number : "))
    if(num >= 0):
        fac(num)

    else:
        print("Enter a Non Negative Integer")


else:
    print("Enter a Valid Choice ranging from 1 to 3")



