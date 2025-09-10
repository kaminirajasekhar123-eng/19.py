tuple1 = (10, 20, 30, 20, 40, 10, 50, 30, 30)
counts = {}
for item in tuple1:
    counts[item] = counts.get(item, 0) + 1
repeated_items = [item for item, count in counts.items() if count > 1]

print("Repeated items:", repeated_items)
