t1 = (10, 20, 30, 40, 50)
print("Original Tuple:", t1)
temp_list = list(t1)
temp_list[2] = 33
t2 = tuple(temp_list)
print("Modify Tuple:", t2)
