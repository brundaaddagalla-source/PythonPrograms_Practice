def extract_symmetric_tuples(test_list):
    symmetric_tuples = set()
    result = set()
    for item in test_list:
        if (item[1], item[0]) in symmetric_tuples:
            result.add(item)
        else:
            symmetric_tuples.add(item)
    return result

test_list = [(6, 7), (2, 3), (7, 6)]
output = extract_symmetric_tuples(test_list)
print("Output:", output)
