class InvalidCreditScoreError(Exception):
    def __str__(self):
        return "not eligible for the bank loan"
try:
    n=input("Please enter your name: ")
    a=input("Please enter your age: ")
    i=input("Please enter your annual income: ")
    c=int(input("Please enter your credit score: "))
    if not a.isdigit() or int(a)<=0:
        raise ValueError("Age should be a positive number!")
    if not i.isdigit() or int(i)<=0 :
        raise ValueError("Annual Income should be a positive number!")
    if (c<300 or c>850):
        raise InvalidCreditScoreError()
    print(f"You are eligible for the bank loan, Congratulations {n}!")
except ValueError as v:
    print(v)
except InvalidCreditScoreError as e:
    print(n,"is",e)
