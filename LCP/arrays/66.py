#plus one -> incrementing the value present in the array by 1
def plusOne(digits:list[int])-> list[int]:
    n=len(digits)
    for i in range(n-1,-1,-1):
       if digits[i]<9:
           digits[i] +=1
           return digits
       else:
           digits[i]=0
    
    return [1] + digits
           


digits=[1,9,9,9]
res=plusOne(digits)
print(res)