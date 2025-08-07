from tkinter import * 
from PIL import ImageTk,Image

root = Tk()
root.title('Icon')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/moon.ico')

#define image
my_img = ImageTk.PhotoImage(Image.open("moon.png"))

#add image to screen
my_label = Label(image=my_img)
my_label.pack()


button_quit = Button(root, text="Exit Program", command=root.quit)
button_quit.pack()

root.mainloop()