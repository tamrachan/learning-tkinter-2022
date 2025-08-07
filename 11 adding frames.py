from tkinter import * 
from PIL import ImageTk,Image

root = Tk()
root.title('Icon')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')

frame = LabelFrame(root, padx=50, pady=50)
frame.pack(padx=10, pady=10)

b = Button(frame, text="Don't Click Here!")
b2 = Button(frame, text="or here...")
b.grid(row=0, column=0) #can grid inside a frame, would normally have an error if mixed
b2.grid(row=1, column=1)

root.mainloop()