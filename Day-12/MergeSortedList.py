a = [1,3,5,6,8,9]
b = [2,4,6,7,8]
ans = []
i = 0
j = 0 
while i<len(a) and j<len(b):
    if a[i] < b[j]:
        ans.append(a[i])
        i+= 1
    else :
        ans.append(b[j])
        j += 1
ans.extend(a[i:])
ans.extend(b[j:])
print(ans)