# n=12345
# number=n
# count=0
# while(number>0):
#     lastdig=number%10
#     count+=1
#     number//=10
# print(count)


#counting number of digits in a number using log10 function

from math import *
n=input("Enter a number: ")
n=int(n)  #safety statement
def countDigits(n):
    if(n>0):
        return int(log10(n)+1)
    else:
        return 1

print(countDigits(n))