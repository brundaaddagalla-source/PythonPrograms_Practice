def split_words(words, separator):
    result = []
    for word in words:
        result.extend(word.split(separator))
    return result

words1 = ["one.two.three", "four.five", "six"]
separator1 = "."
output1 = split_words(words1, separator1)
print(f"Output 1: {output1}")

words2 = ["$easy$", "$problem$"]
separator2 = "$"
output2 = split_words(words2, separator2)
print(f"Output 2: {output2}")


