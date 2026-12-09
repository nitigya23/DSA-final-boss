# def find_duplicates(numbers):
#     for i in range(len(numbers)):
#         for j in range(i+1,len(numbers)):
#             if(numbers[i]==numbers[j]):
#                 return True
#         else:
#             return False
        
# numbers=[23,43,56,78,675,66,23,45,67]
# result=find_duplicates(numbers)

# if result!=False:
#     print("Duplicate found : "+str(result))
# else:
#     print("No duplicates found")
    
    
#optimal code-time complexity is O(n) and space complexity is O(n)


# def find_duplicates(numbers):
#     seen=set()
#     for i in numbers:
#         if i in seen:
#             return i
#         else:
#             seen.add(i)
#     return None

# numbers=[20,43,56,78,675,66,23,45,67]

# result=find_duplicates(numbers) 
# if result is not None:
#     print("Duplicate found: "+str(result))  
# else:
#     print("No duplicates found")


# reducing the space complexity to O(1) by using the input array itself to mark visited elements

def find_duplicates(numbers):
    numbers.sort()  # Sort the array first
    for i in range(1,len(numbers)):
        if(numbers[i]==numbers[i-1]):
            return numbers[i]
        
    return None
        
numbers=[20,43,56,78,675,66,43,45,67]
result=find_duplicates(numbers) 
if result is not None:
    print("duplicate found: "+str(result))
else:
    print("No duplicates found")