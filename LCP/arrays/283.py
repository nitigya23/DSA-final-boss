#move zeroes

def moveZeroes(nums):
    n=len(nums)
    i=0
  
    for j in range(len(nums)):
        if nums[j] != 0:
            nums[i],nums[j] = nums[j], nums[i]
            i+=1
    return nums

nums=[1,0,2,3,54,9,0]
res=moveZeroes(nums)
for x in res:
    print(x,end=" ")
        
        