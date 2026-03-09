d = {'a': 100, 'b': 50, 'c': 200, 'd': 150}

# Convert dictionary items to a list of tuples
items = list(d.items())

# Implementing Bubble Sort (Ascending Order)
n = len(items)
for i in range(n - 1):
    for j in range(n - i - 1):
        if items[j][1] > items[j + 1][1]:  # Compare values
            items[j], items[j + 1] = items[j + 1], items[j]  # Swap

# Convert sorted list of tuples back to dictionary
sorted_dict = dict(items)

print(sorted_dict)
