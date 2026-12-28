import sys
# l=[]
# print(sys.getsizeof(l))

# l.append("hello")
# print(sys.getsizeof(l))



#python lists behave like dynamic arrays

l=[]
for i in range(1,101):
    print(i,sys.getsizeof(l))
    l.append(i)