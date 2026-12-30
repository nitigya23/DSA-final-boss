from array import *
val=array('i',[1,2,3,4,5,6,7,8])

# copying contents of any array to any other array

copyArray=array(val.typecode,(x for x in val))
for x in copyArray:
    print(x,end=" ")
    
    
copyArray.pop(3)
