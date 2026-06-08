from functools import cache
# topDown memonization 
@cache
def rec(n):
    if n == 0:
        return 1
    if n < 0 :
        return 0
    ans = 0
    for i in range(1,6):
        ans += rec(n-i)
    return ans

print(rec(201))