import num_op as num
print("-----MENU-----")
print("1. Prime number checker")
print("2. Palindrome number checker")
print("3. Factorial of a number")
print("4. Exit")
while True:
    c=int(input("\nEnter choice: "))
    if c==1:
        n=int(input("Enter number: "))
        num.isPrimeNumber(n)
    elif c==2:
        n=int(input("Enter number: "))
        num.isPalindromNumber(n)
    elif c==3:
        n=int(input("Enter number: "))
        num.isFactorialNumber(n)
    elif c==4:
        print("Exiting")
        break
    else:
        print("Please enter valid choice")
