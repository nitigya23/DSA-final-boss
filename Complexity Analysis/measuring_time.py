# --------==while loop--------------
import time

start = time.time()
i=1
while(i<101):
    print(i)
    i+=1
    
print("using while loop",time.time()-start)

# ----------------for loop--------------
start =time.time()
for i in range(1,101):
    print(i)
print("using for loop",time.time()-start)