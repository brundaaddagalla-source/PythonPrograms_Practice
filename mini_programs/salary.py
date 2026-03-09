s=int(input("Enter salary: "))
if s<=10000:
    gs=((20/100)*s)+((80/100)*s)+s
    print("Basic salary: ",s)
    print("Gross salary: ",gs)
elif s<=20000:
    gs=((25/100)*s)+((90/100)*s)+s
    print("Basic salary: ",s)
    print("Gross salary: ",gs)
else:
    gs=((30/100)*s)+((95/100)*s)+s
    print("Basic salary: ",s)
    print("Gross salary: ",gs)
