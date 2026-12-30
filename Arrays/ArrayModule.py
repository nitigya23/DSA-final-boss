import array as arr
val=arr.array('d',[1,2,3,4,5,6])  #d-> double (type code)

# print(val) # will print array.array('i',[1,2,3,4,5,6]) as it is

#iterating over array
for i in val:
    print(i,end="\n")
    
print("type code of array is:",val.typecode)  #typecode 

#revrsing an array
val.reverse()
for i in val:
    print(i,end=", ")
    
#updating array
val.insert(1,50)
for i in range(0,len(val)):
    print(val[i],end=" ")
    
    
