import datetime as d
date=input("Enter Date(YYYY-MM-DD):")
try:
    da=d.datetime.strptime(date,'%Y-%m-%d').date()
    pd=d.datetime.today().date()
    days=(da-pd).days
    if days>=0:
        print(days,'left until',da)
    else:
        print(abs(days),'passed since',da)
except ValueError:
    print("Invalid date")
