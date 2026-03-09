import math

def gcd_of_strings(str1, str2):
    gcd_len = math.gcd(len(str1), len(str2))
    candidate = str1[:gcd_len]
    
    if str1 == candidate * (len(str1) // gcd_len) and str2 == candidate * (len(str2) // gcd_len):
        return candidate
    else:
        return ""

str1 = "ABCABC"
str2 = "ABC"
output = gcd_of_strings(str1, str2)
print(f"Output: {output}")
str3 = "ABABAB"
str4 = "ABAB" 
output = gcd_of_strings(str3, str4)
print(f"Output: {output}")




