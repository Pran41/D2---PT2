from curses.textpad import Textbox
from tkinter import*
from datetime import date
lbl = Label(text="Hello, Hi Guys!", fg="white", bg="#072F5F", height=1, width=300)

name_lbl = Label(text="Full Name:", fg="navy", bg="#3895D3")
name_entry = Entry()

def display():
    name = name_entry.get()

    global Message
    message = "Welcome To the Application! \nToday's Date is:"
    greet = "Hello "+name+"\n"
    
    text_box = Text(height=3)
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

btn = Button(text="Begin", command=display, fg="white", bg="1261A0")

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()