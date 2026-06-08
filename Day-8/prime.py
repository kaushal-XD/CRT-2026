def prime(start, n):
    arr = [True]*(n+1)
    arr[0] = False
    arr[1] = False
    p = 2
    while (p*p <= n):
        if (arr[p]):
            for i in range(p * p, n + 1, p):
                arr[i] = False
        p += 1  

    prime_numbers = [p for p in range(start, n + 1) if arr[p]]
    return prime_numbers

arr = prime(0,20);
print(arr)