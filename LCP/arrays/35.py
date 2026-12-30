def searchinsertposition(nums,target):
    s=0
    e=len(nums)-1
    while(s <= e):
        mid = s+ (e-s)//2
        if nums[mid] == target:
            return mid
        elif nums[mid] > target:
            e=mid-1
        else:
            s=mid+1
    
    return s


nums=[1,2,3,4,5,6,7]
target=9
pos=searchinsertposition(nums,target)
print(pos)