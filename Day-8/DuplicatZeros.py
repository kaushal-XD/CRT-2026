def duplicateZeros(nums):
        n = len(nums)
        i = 0
        while(i<n):
            if nums[i] == 0 and i < n-1:
                for a in range(n-1,i+1,-1):
                    nums[a] = nums[a-1]
                nums[i+1] = 0
                i += 2
            i += 1

        return nums
nums = [0,0,0,0,0,0,0]
print(duplicateZeros(nums))