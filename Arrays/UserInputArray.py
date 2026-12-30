import array as arr
n=int(input("enter the number of elements you want to add:"))

arr1= arr.array('i',[])
for i in range(n):
    arr1.append(int(input("enter next number:")))
    
for  x in arr1:
    print(x, end=" ")