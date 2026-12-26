original_list = [2, 6, 9, 33, 6, 22, -16, 2]

new_list = []

for number in original_list:
    if number > 5:
        new_list.append(number + 2)

new_set = set(new_list)

print(original_list)
print(new_set)
