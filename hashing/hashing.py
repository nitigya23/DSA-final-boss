#brute force
'''
n=[5,3,2,2,1,5,5,7,5,10]
m=[10,111,1,9,5,67,2]

for i in range(0,len(m)):
    count=0
    num=m[i]
    for x in range(0,len(n)):   
        if n[x]==num:
            count+=1
    print("frequency of ",num," is: ",count)'''
    
    
#optimal approach-> using hashmap

n=[5,3,2,2,1,5,5,7,5,10]
m=[10,111,1,9,5,67,2]

hash_list=[0]*11  #creating a list of size 11 and initializing all the values to 0
for num in n:
    hash_list[num]+=1
    
for num in m:
    if num<1 or num>10:
        print(0)
    else:
        print(hash_list[num])