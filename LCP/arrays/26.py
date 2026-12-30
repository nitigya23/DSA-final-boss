# remove dupliactes from sorted array

def removeDuplicates(nums):
    if not nums:  # checks if the nums array is empty
        return 0
    i=0
    for j in range(1,len(nums)):
        if(nums[i] != nums[j]):
            i+=1
            nums[i] =nums[j]
            
    return i+1   

nums=[1,1,1,2,2,3,3,4,4,4]
new_array_len=removeDuplicates(nums)
print(new_array_len)