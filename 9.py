colors = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
indices_to_remove = [0, 4, 5]
result = [item for idx, item in enumerate(colors) if idx not in indices_to_remove]
print(result)
