import datetime as d
d1=d.date(day=3,month=3,year=2025)
d2=d.date(day=4,month=4,year=2025)
diff=d2-d1
days=diff.days+1 #+1 is to include both march 3 and april 4
print("Total number of days:",days)
print("Total salary for",days,'days: Rs.',1121*days)
