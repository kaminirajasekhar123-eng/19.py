tuple1 = (('a', 23), ('b', 37), ('c', 11), ('d', 29))
# Given tuple
tuple1 = (('a', 23), ('b', 37), ('c', 11), ('d', 29))

# Sort using the second element of each tuple
sorted_tuple = tuple(sorted(tuple1, key=lambda x: x[1]))

# Output the result
print(sorted_tuple)
