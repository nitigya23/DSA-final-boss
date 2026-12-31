# rotate the array by k steps



# brute force
'''def rotate(nums, k):
    n = len(nums)
    if n == 0:
        return nums
    k %= n  # handles k >= n

    while k > 0:
        value = nums[n - 1]
        for i in range(n - 1, 0, -1):
            nums[i] = nums[i - 1]
        nums[0] = value
        k -= 1

    return nums

nums=[1,2,3,4,5,6,7]
k=3
result = rotate(nums,k)
for x in result:
    print(x,end=' ')
    
    '''
    
# optimal approach
    
def rotate(nums,k):
    n=len(nums)
    k=k%n
    
    nums.reverse()
    
    nums[:k] =reversed(nums[:k])
    nums[k:]= reversed(nums[k:])
   
    
    
nums=[1,2,3,4,5,6,7]
k=3
result= rotate(nums,k)
for x in result:
    print(x)
