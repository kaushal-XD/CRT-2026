arr = [-1,2,-3,4,5,-6]
neg = [a for a in arr if a < 0]
pos = [a for a in arr if a >= 0]

n = len(arr)
ans = [0]*n
posi = 0
negi = 0

for i in range(n):
    if i&1 :
        ans[i] = pos[posi]
        posi += 1
    else :
        ans[i] = neg[negi]
        negi += 1
        
print(ans)



