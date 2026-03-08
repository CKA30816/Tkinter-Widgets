from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("Image Example")
root.geometry("400x400")

label = Label(root, text="Welcome to Tkinter Image App!", font=("Arial", 16))
label.pack(pady=10)

img = Image.open("loser.jpg")
img = img.resize((200, 200))

photo = ImageTk.PhotoImage(img)

image_label = Label(root, image=photo)
image_label.pack(pady=20)

root.mainloop()
