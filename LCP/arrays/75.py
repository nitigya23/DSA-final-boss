# sort 0,1,2

def sort(nums):
    n=len(nums)
    low=0
    mid=0
    high=n-1
    while(mid <=high):
        if nums[mid]==0:
            nums[low],nums[mid] = nums[mid],nums[low]
            low+=1
            mid+=1
        elif(nums[mid]==1):
            mid+=1
        else:
            nums[mid],nums[high]=nums[high],nums[mid]
            high-=1
    return nums
    
    
    
nums=[1,2,0,0,1,2,0,1]
nums=sort(nums)
for x in nums:
    print(x,end=" ")