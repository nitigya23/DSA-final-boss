def linear_search(names,target):
   for i in range(len(names)):
       if(names[i]==target):
           return i
       else:
           return -1
       
names=["Alice","Bob","Charlie","David","Eve"]
target="nitigya"
result=linear_search(names,target)

if(result == -1):
    print(target+" not found")
else:
    print(target+" found at index " +str(result))
    
