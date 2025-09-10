list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]
sub_list = ["h", "i", "j"]

# Access the innermost list ["f", "g"]
innermost_list = list1[2][1][2]

# Extend the innermost list by sub_list
innermost_list.extend(sub_list)

print(list1)
