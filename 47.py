# Given tuple
t1 = (10, 20, 30, 40, 50)
print("Original Tuple:", t1)

# Convert tuple to list (because lists are mutable)
temp_list = list(t1)

# Modify the 3rd element
temp_list[2] = 33

# Convert back to tuple
t2 = tuple(temp_list)
print("Modify Tuple:", t2)
