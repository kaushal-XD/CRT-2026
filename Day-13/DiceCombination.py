import time
#using dynamic Programing to solve this question 3 stage 
# 1. recursion
# 2. memonisation
# 3. bottoms up approch 
n = 25
# 1. recursion 
def recursion(n):
    if n == 0:
        return 1
    if n < 0 :
        return 0
    ans = 0
    for i in range(1,7):
        ans += recursion(n-i)
    return ans
start_time = time.perf_counter()
print(recursion(n))
end_time = time.perf_counter()
print(end_time-start_time)
# 2. Memonisation 
def memo(n,arr):
    if arr[n] != -1:
        return arr[n]
    if n == 0 :
        return 1

    ans = 0
    for i in range(1,7):
        if n-i >= 0 :
            ans += memo(n-i,arr)
    arr[n] = ans
    return arr[n]

arr = [-1]*(n+1)

start_time = time.perf_counter()
print(memo(n,arr))
end_time = time.perf_counter()
print(end_time-start_time)
# 3. BottomsUp Approch 
def BottomsUp(n):
    if n == 0 :
        return 1
    if n < 0 :
        return 0
    arr = [-1]*(n+1)
    arr[0] = 1
    arr[1] = 1
    temp = 2
    j = 0
    for i in range(2,n+1):
        if i < 6 :
            arr[i] = temp
            temp += arr[i]
        else :
            arr[i] = temp
            temp += (arr[i]-arr[j]) 
            j += 1

    return arr[n]


start_time = time.perf_counter()
print(BottomsUp(n))
end_time = time.perf_counter()
print(end_time-start_time)




  