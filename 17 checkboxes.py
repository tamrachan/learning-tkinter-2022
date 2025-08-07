from tkinter import * 
from PIL import ImageTk,Image

root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("400x400")

def show():
	myLabel = Label(root, text=var.get()).pack()

var = StringVar() 
c = Checkbutton(root, text="Check this box, I dare you!", variable=var, onvalue="On", offvalue="Off")
c.deselect()
c.pack()

myButton = Button(root, text="Submit", command=show).pack()






root.mainloop()