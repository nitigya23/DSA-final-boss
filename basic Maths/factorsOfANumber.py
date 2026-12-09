from math import *

#brute force
# n=input("Enter a number: ")
# n=int(n)   #safety statement

# result=[]
# for i in range(1,n+1):
#     if n % i==0:
#         result.append(i)
        
# result.append(n)
# print(result)
   
   
#better approach-> traversing only the half of the numbers from 1 to n/2 becz factors are only present till half of that number
# n=input("Enter a number: ")
# n=int(n)   #safety statement

# result=[]
# for i in range(1,int(n/2)+1):
#     if n % i==0:
#         result.append(i)
        
# result.append(n)
# print(result)


#optimal approach -> using sqaure root of n
num=input("Enter a number: ")
n=int(num)
result=[]
for i in range(1,int(sqrt(n)+1)):
    if n%i==0:
        result.append(i)
    if n//i != i:
        result.append(n//i)
result=sorted(result)
print(result)