from tkinter import * #importing all(*)

root = Tk()

myLabel1 = Label(root, text="Hello World!").grid(row=0, column=0)
myLabel2 = Label(root, text="My name is Tamra Chan").grid(row=1, column=5)
myLabel3 = Label(root, text="Hola           ").grid(row=1, column=1)

#The spacing is relative, if column 0 and column 5, 
#looks like they are next to each other as program ignores other columns


root.mainloop() #makes message stay on screen, closing window = breaking loop

