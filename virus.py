from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry("200x200")

messagebox.showwarning("window name","test to be displayed")

def msg():
    messagebox.showwarning("Alert","Stop virsu found")

button=Button(root,text="scan",command=msg)
button.place(x=40,y=80)

root.mainloop()