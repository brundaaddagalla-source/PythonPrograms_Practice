n=int(input("Enter number of values: "))
a=[]
for i in range(n):
    x=int(input("Enter value"))
    a.append(x)
print(a)
maxi=a[0]
for i in a:
    if i>maxi:
        maxi=i
print("Maximum value: ",maxi, max(a))
    
