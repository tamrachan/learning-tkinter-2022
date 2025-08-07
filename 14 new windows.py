from tkinter import * 
from PIL import ImageTk,Image
from tkinter import messagebox


root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')

def open():
	top = Toplevel()
	top.title('Blonde guy')
	top.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/moon.ico')
	global my_img #For some reason this needs to be global for image to show
	my_img = ImageTk.PhotoImage(Image.open("Images/guy4.jpg"))
	my_label = Label(top, image=my_img).pack()
	btn2 = Button(top, text="close window", command=top.destroy).pack()


btn = Button(root, text="Open Sesame", command=open).pack()



mainloop()