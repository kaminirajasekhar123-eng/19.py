# Given tuple
tuple1 = (10, 20, 30, 40, 50)

# Item to remove
item_to_remove = 30

# Create a new tuple without the item
tuple2 = tuple(item for item in tuple1 if item != item_to_remove)

print("Original tuple:", tuple1)
print("Tuple after removing", item_to_remove, ":", tuple2)
