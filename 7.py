list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]
sub_list = ["h", "i", "j"]
innermost_list = list1[2][1][2]
innermost_list.extend(sub_list)
print(list1)
