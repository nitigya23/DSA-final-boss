n=12345
number=n
rev=0
while(number>0):
    lastdg=number%10
    rev=rev*10+lastdg
    number//=10
print(rev)