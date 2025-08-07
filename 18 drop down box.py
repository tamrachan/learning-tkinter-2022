from tkinter import * 
from PIL import ImageTk,Image

root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("400x400")


def show():
	myLabel = Label(root, text=clicked.get()).pack()

options = [
	"Monday", 
	"Tuesday", 
	"Wednesday", 
	"Thursday", 
	"Friday"
]

clicked = StringVar()
clicked.set(options[0]) #default option

drop = OptionMenu(root, clicked, *options) #Remember the STAR
drop.pack()

myButton = Button(root, text="Show Selection", command=show).pack()


root.mainloop()