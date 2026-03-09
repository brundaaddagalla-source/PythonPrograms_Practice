d1=eval(input("Enter dictionary 1: "))
d2=eval(input("Enter dictionary 2: "))
d3=d2
for i in d2:
    if i in d1:
        x=d1[i]+d2[i]
        d3[i]=x
for i in d1:
    if i not in d3:
        d3[i]=d1[i]
print(d3)
