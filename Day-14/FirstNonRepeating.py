from collections import Counter

arr = [1,2,3,2,1,4,5]
countr = Counter(arr)
for key , val in countr.items() :
    if val == 1 :
        print(key)
        break
else :
    print("no repeating element")
