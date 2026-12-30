from numpy import *
val= linspace(10,20,5)  #both upper and lower limits are included
for x in val:
    print(x, end=" ")
    
print("\n")    
    
#arange method
arr1 = arange(10,20,3)  #lower limit is included but upper limit isnt included
for x in arr1:
    print(x,end=" ")
    


print("\n")

#logspace method
arr2=logspace(10,20,2)
for x in arr2:
    print(x,end=" ")

print("\n")

# setting up every element of array to zero
arr3=zeros(10)  # number of elements to put up
for x in arr3:
    print(x,end=" ,")
    

print("\n")


# setting up every element of array to one
arr4=ones(10)  # number of elements to put up
for x in arr4:
    print(x,end=" ,")


print("\n")

#settign up every element of array to a specific number
val2= full(10,5)  #full(size,value)
for x in val2:
    print(x,end=" ,")