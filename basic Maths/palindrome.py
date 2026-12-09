n=121
number=n
rev=0
while(number>0):
    lastdg=number%10
    rev=rev*10+lastdg
    number//=10

if(rev==n):
    print(str(n) +" is a "+" Palindrome")
else:
    print(str(n) +"is not a Palindrome")