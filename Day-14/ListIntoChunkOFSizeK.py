def func(arr,k):
    n = len(arr)
    i = 0
    ans = []
    while i < n:
        temparr = []
        j = 0
        while j < k and i < n:
            temparr.append(arr[i])
            i += 1
            j += 1
        ans.append(temparr)
    print(ans)

k = 7
arr = [1,2,3,4,5,6,7,8]
func(arr,k)