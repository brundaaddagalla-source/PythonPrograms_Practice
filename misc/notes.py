f=open("C:\\Users\\Hp\\Desktop\\notes.txt",'r')
data=f.read()
l=data.split('\n')
print("-----NUMBER OF WORDS PER LINE-----")
c=1
for i in l:
    p=i.split()
    print("Number of words in line",c,":",len(p))
    c+=1
data=data.strip()
print("\n-----NUMBER OF VOWELS-----")
c=0
for i in data:
    if i in "aeiouAEIOU":
        c+=1
print("There are",c,"vowels in the file")
print("\n-----FREQUENCY OF A WORD-----")
d=data.split()
t=input("Enter word to be searched: ")
c=0
for i in d:
    if i.lower()==t.lower():
        c+=1
print("The frequency of",t,"in the file is",c)
f.close()
