 # find the only single number amid of all repeated values
"""def singleNumber( nums: list[int]) -> int:
        freq={}
        n=len(nums)
        for i in range(n):
            num=nums[i]
            freq[num]=freq.get(num,0)+1

        for num,count in freq.items():
            if count==1:
                return num
            
nums=[1,4,4,5,5,7]
print(singleNumber(nums))
"""

#Using XOR
def SingleNumber(nums):
    ans=0
    for num in nums:
        ans^=num
        
    return ans

nums=[2,2,1,1,5]
print(SingleNumber(nums))
