nums=[5,6,7,1,1,1,1,5,6,7,9,111,1,1,7,9,8]
freq_map={}   #empty dictionary 
for i in range(0,len(nums)):
    if nums[i] in freq_map:
        freq_map[nums[i]] +=1   #incrementing the value of the key if it is already present in the dictionary
    else:
        freq_map[nums[i]] = 1    #if the value is encountered in the list of rthe very first time then initilaizing the value of that key to 1 in the dictionary
print(freq_map,end=" ")




#using hashmap

hashmap={}  #empty dictionary
n=len(nums)

for i in range(0,n):
    hashmap[nums[i]]=hashmap.get(nums[i],0)+1
    #if the key is already present in the dictionary then it will return its value otherwise it will return 0 and then we are adding 1 to it
print(hashmap,end=" ")