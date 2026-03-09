import itertools as it
s=input("Enter string of numbers: ")
velunexorai=s
p=set(it.permutations(velunexorai))
c=0
for i in p:
    se=so=0
    for j in range(0,len(i)):
        if j%2==0:
            se+=int(i[j])
        else:
            so+=int(i[j])
    if se==so:
        c+=1
print("Number of distinct permutations where number is balanced: ",c)
        
