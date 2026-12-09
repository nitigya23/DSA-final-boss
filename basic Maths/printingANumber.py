n = 1234
digits = len(str(n))
num = n

while num > 0:
    firstdig = num // (10 ** (digits - 1))
    print(firstdig)

    num = num % (10 ** (digits - 1))
    digits -= 1
    


#using string-second approach

# n=1234
# number=str(n)

# for i in range(0,len(number)):
#     print(number[i])
    
    
