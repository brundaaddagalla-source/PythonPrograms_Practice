s=input("Enter the string of digits: ")
while len(s)>2:
    ns=''
    for i in range(len(s)-1):
        d=(int(s[i])+int(s[i+1]))%10
        ns+=str(d)
    s=ns
if s[0]==s[1]:
    print(True)
else:
    print(False)
