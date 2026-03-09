li=list(map(int,input("Enter list values: ").split()))
if all(0<=x<=9 for x in li):
    while len(li)>1:
        p=[]
        for i in range(len(li)-1):
            p.append((li[i]+li[i+1])%10)
        li=p
    print("Triangular sum: ",li[0])
else:
    print("All numbers must be digits")

