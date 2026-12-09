# brute force
#constraint=> 'a'<=s[i]>='z'
# s="azyyzaaa"
# q=['d','a','y','x']

# for i in q:
#     count=0
#     for x in s:
#         if x==i:
#             count+=1    
#     print("the frquency of ",i," is: ",count)
    
    
#optimal approach using hash_map
#constraint=> 'a'<=s[i]>='z'

# s = "azyyzaaa"
# q = ['d', 'a', 'y', 'x']

# hash_list = [0] * 26

# for ch in s:
#     ascii_val = ord(ch)
#     index = ascii_val - 97
#     hash_list[index] += 1

# for ch in q:
#     ascii_val = ord(ch)
#     index = ascii_val - 97
#     print(ch,":",hash_list[index])
    



#constraint=> s[i] can be any symbol or any capital or lowercase letter as well

s="abAfshjijhjb$55*"
q=['a','A','%','*','$','s','j']

hash_list=[0]*127 #since there are 128 ascii characters including lowercase,uppercase and symbols eveerything
for ch in s:
    ascii_val=ord(ch)
    hash_list[ascii_val]+=1
for ch in q:
    ascii_val=ord(ch)
    print(ch,':',hash_list[ascii_val])