def count_complete_pairs(set1, set2):
    complete_pairs = 0
    pairs = []
    for s1 in set1:
        for s2 in set2:
            combined = s1 + s2
            unique_chars = set(combined)
            if len(unique_chars) == 26:
                complete_pairs += 1
                pairs.append(s1 + s2)            
    return complete_pairs, pairs

set1 = ["abcdefgh", "mycountryindia", "lmnopqrst", "abc"]
set2 = ["ijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz", "defghijklmnopqrstuvwxyz"]

result, pairs = count_complete_pairs(set1, set2)

print(f"Output : {result}")
print("The total complete pairs that are forming are:")
for p in pairs:
    print(p)




