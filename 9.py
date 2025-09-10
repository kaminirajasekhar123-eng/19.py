colors = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

# Indices to remove
indices_to_remove = [0, 4, 5]

# Create a new list excluding those indices
result = [item for idx, item in enumerate(colors) if idx not in indices_to_remove]

print(result)
