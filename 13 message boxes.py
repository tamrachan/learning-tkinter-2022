from tkinter import * 
from PIL import ImageTk,Image
from tkinter import messagebox


root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')

def popup():
	response = messagebox.showwarning("This is my Popup!", "Hello World!")
	Label(root, text=response).pack() #returns ok
	if response == "ok": 
		Label(root, text="You clicked ok").pack() 
	else: 
		Label(root, text="You clicked no").pack() 

Button(root, text="Popup", command=popup).pack()

mainloop()