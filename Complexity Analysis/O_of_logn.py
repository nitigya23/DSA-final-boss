def find_name(names,target_name):
    left=0
    right=len(names)-1
    while(left<=right):
        middle=(left+right)//2
        if(names[middle]==target_name):
            return middle
        elif(names[middle]<target_name):
            left=middle+1
        else:
            right=middle-1
        return -1

names=["Alice","Bob","Charlie","David","Eve"]
target_name="Charlie"
result=find_name(names,target_name)

if(result!=-1):
    print(target_name+" found at index "+str(result))
else:
    print(target_name+" not found")