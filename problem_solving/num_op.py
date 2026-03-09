def isPrimeNumber(n):
    f=1
    for i in range(2,n):
        if n%i==0:
            f=0
            break
    if f==1:
        print(n,"is a prime number")
    else:
        print(n,"is not a prime number")

def isPalindromNumber(n):
    if str(n)==str(n)[::-1]:
        print(n,"is a palindrome number")
    else:
        print(n,"is not a palindrome number")

def isFactorialNumber(n):
    f=1
    for i in range(2,n+1):
        f*=i
    print("Factorial of",n,":",f)
