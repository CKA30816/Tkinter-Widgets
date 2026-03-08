from tkinter import *

def open_window():
    top = Toplevel()
    top.title("New Window")
    top.geometry("250x150")

    label = Label(top, text="This is a Top Level Window!")
    label.pack(pady=40)

root = Tk()
root.title("Main Window")
root.geometry("300x200")

button = Button(root, text="Open New Window", command=open_window)
button.pack(pady=60)

root.mainloop()