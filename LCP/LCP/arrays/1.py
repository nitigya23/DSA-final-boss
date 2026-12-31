#two sum
'''
def TwoSum(nums,target):
    n=len(nums)
    i=0
    j=n-1
    for i in range(0,n):
        for j in range(i+1,n):
            if(i!=j):
                if(nums[i] + nums[j]==target):
                    return i,j
        
nums=[2,11,7,12]
target=9
res=TwoSum(nums,target)
print(res)
'''

#optimal approach-1 (using map)
def TwoSumMap(nums,target):
   map={}
   for i,num in enumerate(nums):
       complement = target - num
       if complement in map:
           return [map[complement],i]
       map[num]=i  # stores the number along with index in map , it doesn't returns i or j
            
            
nums=[2,7,11,15]
print(TwoSumMap(nums,9))
