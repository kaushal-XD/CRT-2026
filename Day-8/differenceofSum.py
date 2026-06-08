def differenceofSum(n: int, m: int) -> int:
    sum1 = 0
    sum2 = 0
    for a in range(1,m+1):
        if a%n == 0 :
            sum2 += a
        else :
            sum1 += a
    return sum1 - sum2 


n = 4
m = 20
print(differenceofSum(n, m))