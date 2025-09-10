list1 = ["Hello ", "take "]
list2 = ["Dear", "Sir"]

# Create a new list with concatenated combinations
result = [i + j for i in list1 for j in list2]

# Print the result
print(result)
