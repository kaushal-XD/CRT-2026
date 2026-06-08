def DectoNBase(n,num):
    map = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ans = ""
    while(num):
        r = num%n
        ans = map[r] + ans
        num //=n
    return ans

n = 21
num = 5678
print(DectoNBase(n,num))

