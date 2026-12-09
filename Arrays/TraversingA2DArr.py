classroom=[
    [56,89,78,78],
    [67,78,83,67],
    [23,45,66,56]
]
n=len(classroom)
m=len(classroom[0])

# row wise traversal
print("row wise traversal:\n")
for i in range(0,n):
    for j in range(0,m):
        print(classroom[i][j],end=" ")
    print()
            
#column wise traversal
print("Column wise traversal:\n")
for i in range(0,m):
    for j in range(0,n):
        print(classroom[j][i],end=" ")
    print()  