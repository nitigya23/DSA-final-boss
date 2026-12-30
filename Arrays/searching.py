from array import *

# item=int(input("Enter an element you want to search: "))
arr1=array('i',[11,2,3,4,43,45,67,85,75,456,332])
for x in arr1:
    if(x==item):
        print("  item found  ")

print("  item not found  ")
    
    
    
#in-built method to search element in an array

i=arr1.index(43)
print(i)