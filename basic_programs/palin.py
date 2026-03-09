n=int(input('enter a number: '))
nsave=n
rev=0
while n>0:
    rev=rev*10+(n%10)
    n=n//10
if rev==nsave:
    print('palindrome')
else:
    print('not palindrome')
