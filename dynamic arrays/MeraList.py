import ctypes

class MeraList:
    def __init__(self):
        self.size=1   #size of the list
        self.n=0  #current number of elements in the list
        #create a C type array with size=self.size
        
        self.A=self.__make_array(self.size)
        
    def __len__(self): #magic method
        return self.n

    def __str__(self):
        result = ""
        for i in range(self.n):
            result += str(self.A[i]) + ', '
        
        return '[' + result[:-2] + ']'
            
    
    def append(self,item):
        if self.n==self.size:  #then resize the array,doubling its size
            self.__resize(self.size*2) 
        
        self.A[self.n]=item
        self.n+=1  #increase the size by 1
            
        
    def __getitem__(self, index):
        if 0 <= index < self.n:
            return self.A[index]
        else:
            return 'IndexError- Index out of range error'
        
    def pop(self):
        if(self.n==0):
            return 'Empty List'
        print(self.A[self.n-1])
        self.n-=1
          
    def clear(self):   #assigning the intial conditions when the list was empty
        self.n=0
        self.size=1
    
    def insert(self,pos,item):
        if not (0 <= pos <= self.n):
            return 'IndexError- Index out of range error'
        if self.n==self.size:
            self.__resize(self.size*2)
        for i in range(self.n,pos,-1):
            self.A[i]=self.A[i-1]
        
        self.A[pos]=item
        self.n+=1
        
    def remove(self,item):
        pos=self.find(item)
        if type(pos)==int:
            #delete
            self.__delitem__(pos)
        
        else:
            return pos
            
            
        
    
    def find(self,item): 
        for i in range(self.n):
            if self.A[i]==item:
                return i
        return 'ValueError - not in list'
                
    def __resize(self,new_capacity):  #new capacity is double the size of intial array
        # create a new arary of new size= new capacity
        B=self.__make_array(new_capacity)
        self.size=new_capacity

        #copy the contents of Array A to B
        for i in range(self.n):
            B[i]=self.A[i]
        
        #reassign A
        self.A=B
    
    
    def __delitem__(self,pos): #delete
        if 0<=pos<self.n:
            
            for i in range(pos,self.n-1):
                self.A[i]=self.A[i+1]   #shifting of elements to left
            self.n-=1
            
                    
    def __make_array(self,capacity):
        return(capacity*ctypes.py_object)()   #this will create a C-type array which is static,referrential with a capacity


L=MeraList()
L.append(10)
L.append(20)
L.append(30)
L.append(40)
L.append(50)

print(L)
print(L.find(50))
L.insert(2,100)
print(L)


del L[100]
print("after deletion",L)


L.remove(50)
print(L)

