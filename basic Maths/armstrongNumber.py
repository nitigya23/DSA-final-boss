n=input("Enter a number: ")
n=int(n)  #safety statement
num =n
sum=0
while(num>0):
    lastdig=num%10
    sum+=lastdig**3
    num//=10
if(sum==n):
    print(str(n) +" is an Armstrong Number")
else:
    print(str(n) +" is not an Armstrong Number")
    
