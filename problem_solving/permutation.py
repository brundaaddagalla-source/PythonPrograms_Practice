import itertools as it
n=int(input("Enter n, number of integers: "))
o=[i for i in range(1,n+1)]
p=it.permutations(o)
d=0
for i in p:
    f=0
    for j in range(n):
        if i[j]==o[j]:
            f=1
            break
    if f==0:
        d+=1
print("Number of derangements for intergers from 1 to",n,":",d)
