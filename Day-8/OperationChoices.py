def OperationChoices(c, a, b):
    if c == 1 :
        return a+b
    elif c ==2 :
        return a-b
    elif c == 4:
        return a/b
    else :
        return a*b

a = 10
b = 20
c = 2
print(OperationChoices(c, a, b))