#find repeated and missing number

#brute force
'''
def RandM(nums:list[list[int]]):
    n=len(nums)
    repeated=missing=-1
    for i in range(1,n*n+1):
        count=0
        
        for j in range(0,n):
            for k in range(0,n):
                if(i==nums[j][k]):
                    count+=1
        
        if count==2:
            repeated=i
        if count==0:
            missing=i
            
    return (repeated,missing)

nums=[[1,2,3],[5,4,6],[7,2,9]]
res=RandM(nums)
print(res)'''


#better approach
"""
def RepandMiss(grid):
        n=len(grid)
        freq={}
        for i in range(0,n):
            for j in range(0,n):
                freq[grid[i][j]]=freq.get(grid[i][j],0)+1
                
            
        rep=-1
        miss=-1
        for i in range(0,n*n+1):
            count=freq.get(i,0)
            if count==2:
                rep=i
            elif count==0:
                miss=i
                
        return [rep,miss]



nums = [[1, 2, 3], [5, 4, 6], [7, 2, 9]]
print(RepandMiss(nums))"""


#optimal approach
def MandR(grid):
        n=len(grid)
        N=n*n
        
        exp_sum=N*(N+1) //2
        exp_sq_sum=N*(N+1)*(2*N+1)//6
        
        actual_sum=0
        actual_sq_sum=0
        
        for i in range(n):
            for j in range(n):
                actual_sum+= grid[i][j]
                actual_sq_sum+=grid[i][j] *grid[i][j]
        
        # val1 = R - M, val2 = R^2 - M^2    
        val1=actual_sum -exp_sum
        val2=actual_sq_sum-exp_sq_sum
        
        #R+M=(R^2-M^2)/(R-M)
        sum_rm=val2//val1
        
        repeated=(val1+sum_rm)//2
        missing=repeated-val1
        
        return [repeated,missing]
   
    
grid=[[1,2,3],[5,4,6],[7,2,9]]
print(MandR(grid))