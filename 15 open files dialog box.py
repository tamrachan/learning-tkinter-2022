from tkinter import * 
from PIL import ImageTk,Image
from tkinter import filedialog

root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')

def open():
	global my_image
	root.filename = filedialog.askopenfilename(initialdir="C:/Users/tamra/OneDrive/Documents/Python GUI/Images", title="Select a file", filetypes=(("jpeg files","*.jpg"),("all files", "*.*")))
	
	my_image = ImageTk.PhotoImage(Image.open(root.filename))
	my_image_label = Label(image=my_image).pack()


my_btn = Button(root, text="Open File", command=open).pack()


root.mainloop()