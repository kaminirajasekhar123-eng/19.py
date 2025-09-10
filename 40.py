tuple1 = (10, 20, 30, 40, 50)
item_to_remove = 30
tuple2 = tuple(item for item in tuple1 if item != item_to_remove)
print("Original tuple:", tuple1)
print("Tuple after removing", item_to_remove, ":", tuple2)
