n=int(input("Enter n: "))
a=int(input("Enter a: "))
b=int(input("Enter b: "))
c=int(input("Enter c: "))
co=0
num=1
while True:
    if num%a==0 or num%b==0 or num%c==0:
        co+=1
        if co==n:
            break
    num+=1
print("The",n,"ugly number divisible by",a,"or",b,"or",c,"is:",num)
