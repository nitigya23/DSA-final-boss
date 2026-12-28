def Head_print(n):
    if n==0:
        return
    Head_print(n-1)  #recursive call happens first
    print(n)  #work happens after returning 
    #prints(1,2,3,..)
Head_print(4)