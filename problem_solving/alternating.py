import itertools as it
n=int(input("Enter n: "))
k=int(input("Enter k: "))
num=[i for i in range(1,n+1)]
p=[]
per=it.permutations(num)
for i in per:
    a=1
    for j in range(len(i)-1):
        if i[j]%2==i[j+1]%2:
            a=0
            break
    if a==1:
        p.append(i)
p.sort()
if k<=len(p):
    print("Alternating permutation",k,":",list(p[k-1]))
else:
    print("Alternating permutation",k,":",[])
