n=[5,3,2,2,1,5,5,7,5,10]
m=[10,111,1,9,5,67,2]

hash_dict={}

for i in n:
    hash_dict[i]=hash_dict.get(i,0)+1
    
for i in range(0,len(m)):
    print(m[i], " appears in m-> ",hash_dict.get(i,0)," times")