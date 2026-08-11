from tkinter import *


root=Tk()
root.title("My_calc") 

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)


frame1 = Frame(root)
frame1.grid(row=0, column=0, sticky=(N, W, E))

frame1.columnconfigure(0, weight=1)
frame1.rowconfigure(0, weight=1)

frame2 = Frame(root)
frame2.grid(row=1, column=0, sticky=(E, W))

frame2.columnconfigure(0, weight=1)
frame2.rowconfigure(0, weight=1)
frame2.columnconfigure(1, weight=1)
frame2.rowconfigure(1, weight=1)
frame2.columnconfigure(2, weight=1)
frame2.rowconfigure(2, weight=1)
frame2.columnconfigure(3, weight=1)
frame2.rowconfigure(3, weight=1)

field = Entry(frame1, font=("Arial", 72, "bold"), justify="right")
field.grid(row=0, column=0,sticky=('NSWE'))

#root.geometry('600x800')

def input(value):
    index = len(field.get())+1
    if value=='C': field.delete(0, 100)
    else: field.insert(index, value)
        

def math(value):
    global a
    global b
    a = int(field.get())
    b = value
    field.delete(0, 100)
    print(a, b)

def calc():
    global c
    c = int(field.get())
    field.delete(0, 100)
    if b=='+': field.insert(0, a+c)
    elif b=='-': field.insert(0, a-c)
    elif b=='/': field.insert(0, a/c)
    elif b=='*': field.insert(0, a*c)

digits = [1,2,3,4,5,6,7,8,9,0,'+','-','*','/','=','C']

buttons = []

matrix = [
    [0,0],
    [0,1],
    [0,2],
    [1,0],
    [1,1],
    [1,2],
    [2,0],
    [2,1],
    [2,2],
    [3,1],
    [0,3],
    [1,3],
    [2,3],
    [3,3],
    [3,2],
    [3,0],
]

for i in range(len(digits)):
   
   buttons.append(Button(frame2, 
                         padx=5,
                         pady=30,
                         font=('Arial', 24, 'bold'),
                         fg='white',
                         bg='blue',
                         text=str(digits[i]), 
                         command=lambda i=i: input(digits[i])))
   
   buttons[i].grid(row=matrix[i][0], 
                   column=matrix[i][1], 
                   padx=5, 
                   pady=5,
                   sticky=('NSWE'))
 
   
buttons[14].config(command=calc)
buttons[10].config(command=lambda: math('+'))
buttons[11].config(command=lambda: math('-'))
buttons[12].config(command=lambda: math('*'))
buttons[13].config(command=lambda: math('/'))

root.mainloop()