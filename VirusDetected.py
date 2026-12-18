from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

button = Button(root, text="Scan for Virus", command=msg)
button.place(x=40, y=80)

def msg2():
    messagebox.showinfo("Information!", "Your PC might have a virus")

button2 = Button(root, text="Info Box", command=msg2)
button2.place(x = 40, y = 50)

def msg3():
    answer = messagebox.askyesno("Confirmation", "Do you want to continue?")
    if answer:
        print("You clicked yes.")
    else:
        print("You clicked NO.")

button3 = Button(root, text="Ask it", command=msg3)
button3.place(x = 40, y = 20)

def msg4():
    answer = messagebox.askokcancel("About Virus", "Installing this application might give your PC a VIRUS!")
    if answer:
        print("You clicked OKAY!")
    else:
        print("You clicked NO!")

button4 = Button(root, text="Query", command = msg4)
button4.place(x = 40, y=110)

root.mainloop()