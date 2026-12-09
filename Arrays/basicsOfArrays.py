marks=[88,98,23,43,56,54]

# accessing elements
print(marks[5])

# appending at the end
marks.append(100)

# adding element at a specific index
marks.insert(2, 55)

# removing element from the end
marks.pop()

# removing a specific element by value
marks.remove(43)

# removing an element by index
marks.pop(1)

print(marks, "\n")
# slicing operation
print(marks[1:4])