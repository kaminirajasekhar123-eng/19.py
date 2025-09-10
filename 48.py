# Given tuples
tup1 = (18, 23, 2, 9)
tup2 = (10, 3, 11)

# Convert each into a nested tuple (a tuple inside a tuple)
nested_tup1 = (tup1,)
nested_tup2 = (tup2,)

print("Tuple 1:", nested_tup1)
print("Tuple 2:", nested_tup2)

# Concatenate nested tuples
concatenated = nested_tup1 + nested_tup2

print("Tuples after Concatenating:", concatenated)
