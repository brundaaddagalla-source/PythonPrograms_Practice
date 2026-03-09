import mysql.connector as mysql
import tkinter as tk
from tkinter import messagebox

def connect():
    return mysql.connect(
        host="localhost",
        user="root",
        password="brunda1705",
        database="calc")
expression=""
def press(n):
    global expression
    expression=expression+str(n)
    equation.set(expression)
def equalpress():
    try:
        global expression
        total=str(eval(expression))
        equation.set(total)
        conn=connect()
        cursor=conn.cursor()
        cursor.execute("insert into history(expression,result) values (%s %s)", (expression, total))
        conn.commit()
        conn.close()
        expression=""
    except:
        equation.set("error")
        expression=""
def clear():
    global expression
    expression=""
    equation.set("")
def history():
    conn=mysql.connect()
    cursor=conn.cursor()
    cursor.execute("select * from history order by id desc limit 25")
    r=cursor.fetchall()
    conn.close()
    t=""
    for i in r:
        e=r[0]
        re=r[1]
        t+=e+'='+r+'\n'
        messagebox.showinfo("History",t if t else "No history")

root=tk.Tk() #root window or main application
root.title("Calculator")
root.geometry("500x500")
equation=tk.StringVar() #used to store and manage string values that are displayed in widgets like entry, label. when this is updated, widget is also automatically updated. necessary
#entry is a text box widget, allows user to type or display a single line of text
entry=tk.Entry(root, #window in which widget is to be displayed, necessary
               textvariable=equation, #links entry boc with the equation(StringVar()), styling
               font=("Arial",18), #sets the font style, styling
               bd=10, #border around the entry widget, styling
               insertwidth=2, #width of the blinking cursor, styling
               width=14, #controls how wide the box looks, styling
               relief="ridge", #border style, styling
               justify="right")#text inside box is alogned 
entry.grid(row=0, column=0, #put entry in first row, first column of the grid
           columnspan=4) #make the grid stretch across 4 columns
buttons=[
    ('7',1,0),('8',1,1),('9',1,2),('/',1,3),
    ('4',2,0),('5',2,1),('6',2,2),('*',2,3),
    ('1',3,0),('2',3,1),('3',3,2),('-',3,3),
    ('0',4,0),('.',4,1),('+',4,2),('=',4,3),
    ]
for (i,j,k) in buttons:
    if i=='=':
        #root- parent window, test=i- shows the number on the button, padx&pady- button size
        b=tk.Button(root, text=i, padx=20, pady=20, font=("Arial",14),command=equalpress)
    else:
        b=tk.Button(root, text=i, padx=20, pady=20, font=("Arial",14),command= lambda t=i:press(t))
        #the lambda creates a small anonymous function that waits until the button is clicked
        #t=i remembers the correct button value
        #if we use command=press(text), it would run immedietly instead of waiting for the button ckick
    b.grid(row=j,column=k, sticky='nsew')#places the button in the calculator, stick=nsew makes the button expland to fill the grid cell
cb=tk.Button(root, text='C', padx=20, pady=20, font=("Arial",14), command=clear)
cb.grid(row=5, column=0, columnspan=4, stick='nsew')
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)
root.mainloop()
