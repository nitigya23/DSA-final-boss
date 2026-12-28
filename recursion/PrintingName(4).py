def Name():
    global count
    
    if count==4:
        return 
    print("nitigya")
    count+=1
    Name()
count=0
Name()

