# maximum subarray sum
def maxSubArray(nums):
    n=len(nums)
    current_sum=nums[0]
    max_sum=nums[0]
    for i in range(0,n):
        for j in range(i+1,n):
            # print(nums[i:j])   #to print all the subarrays using slicing technique
            current_sum=current_sum+nums[j]  
            max_sum=max(max_sum,current_sum) 
    return max_sum
        
nums=[1,-2,5,4,2]
max_sum=maxSubArray(nums)
print(max_sum)


#kadane's algo- it says if curr_sum is negative at any instance then make the curr_sum=0 and return max_sum

def kadane(nums):
    n=len(nums)
    current_sum=nums[0]
    max_sum=nums[0]
    for i in range(1,n):
        if current_sum<0:
            current_sum=0
            current_sum=current_sum+nums[i]  
            max_sum=max(max_sum,current_sum) 
    return max_sum