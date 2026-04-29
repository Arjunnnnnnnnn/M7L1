from tkinter import *
import datetime
a=Tk()
a.title("ARJUN GPT")
a.geometry("500x300")
def reply():
    x=e.get()
    global message
    say=f"Nice to meet you, {x.lstrip('What is your name?')}!"
    e.insert(END, say)

l=Label(text = f"The date today is : {datetime.date.today()}", fg="white", bg="black", width=100, height=5)
e=Entry(fg='black',bg='white', width= 100)
e.insert(0, 'What is your name?')
b=Button(text='Click for NO REASON!', fg='white', bg='magenta', width=35, height=5, command=reply)

l.pack()
e.pack()
b.pack()
a.mainloop()

