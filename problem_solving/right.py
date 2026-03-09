g=[]
r=int(input("Enter number of rows: "))
c=int(input("Enter number of columns: "))
for i in range(r):
    print("\nEnter row",i+1,"elements")
    l=[]
    for j in range(c):
        x=int(input("Enter element: "))
        l.append(x)
    g.append(l)
co=0
for i in range(r):
    for j in range(c):
        if g[i][j]==1:
            rc=sum(g[i][k] for k in range(c) if k!=j)
            cc=sum(g[k][j] for k in range(r) if k!=i)
            co+=rc*cc
print("\nNumber of right triangles: ",co)
