s = "aaabbbcccc"
temp = s[0]
ans = temp
count = 1
for a in s[1:]:
    if temp == a :
        count += 1
    else :
        temp = a
        ans += str(count)
        ans += temp 
        count = 1
ans += str(count)
print(ans)