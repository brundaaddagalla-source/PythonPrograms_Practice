test_list = [(54, 2), (34, 55), (222, 23), (12, 45), (78, )]
K = 2

result = []
for tup in test_list:
    if len(tup) == K:
        result.append(tup)  # Correct indentation here

print(result)
