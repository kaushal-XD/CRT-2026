
def OperationsBinaryString(s):
    n = len(s)
    if not s :
        return -1
    
    a = int(s[-1])
    for i in range(n-2,-1,-2):
        operator = s[i]
        b = int(s[i-1])
        if operator == 'A' :
            a = a&b
        elif operator == 'B' :
            a = a|b
        elif operator == 'C' :
            a = a^b
    return a
s = "0C1A1B1C1C1B0A0"
print(OperationsBinaryString(s))
