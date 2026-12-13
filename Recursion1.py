
def Print1To10(n):

    if(n>10):
        return

    print(n)

    Print1To10(n + 1)

Print1To10(1)

