import logging
logging.basicConfig(
    filename='atm_log.txt',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
class NegativeAmountError(Exception):
    def __str__(self):
        return "The amount should be a positive number!"
c=0
try:
    b=int(input("Enter balance: "))
except ValueError:
    print("Invalid Balance")
    b=0
while c<3:
    try:
        w=input("Enter withdrawl amount: ")
        if not w.isdigit():
            raise ValueError("Withdrawl must be a number")
        w=int(w)
        if w<0:
            raise NegativeAmountError()
        if w>b:
            raise ValueError("Insufficient Balance")
        print("Withdrawl Sucessful")
        b-=w
        print("Withdrwal of Rs.",w,"successful")
        c+=1
    except ValueError as v:
        print(v)
        logging.error(v)
        c+=1
    except NegativeAmountError as n:
        print(n)
        logging.error(n)
        c+=1
    finally:
        print("Remaining Balance: ",b)
