def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None :
    i=m-1
    j=n-1
    k=m+n-1
    while(i>=0 and j>=0):
        if nums1[i]> nums2[j]:
            nums1[k] = nums1[i]
            i-=1
            k-=1
            
        else:
            nums1[k] = nums2[j]
            k-=1
            j-=1
        
    while(j>=0):
        nums1[k]=nums2[j]
        j-=1
        k-=1
        
        
        
nums1=[1,3,5,7,9,0,0,0,0,0]
nums2=[2,4,6,8,10]
m=5
n=len(nums2)
merge(nums1,m,nums2,n)  
for x in nums1:
    print(x,end=" ")