from tkinter import * #importing all(*)

root = Tk()

e = Entry(root, width=50, bg="blue", fg="white")
e.pack()

def myClick(): #making a function
	myLabel = Label(root, text="Look I clicked a Button!!")
	myLabel.pack() #pack is like print

myButton = Button(root, text="Click Me!", padx=20, pady=50, command=myClick, fg="#000000", bg="cyan") 
#can disable button with state=DISABLED
#change size of button with padx=number and pady=number
#command=function name WITHOUT brackets
#fg=colour code/"colour" to change text colour
#bg=colour code/"colour" to change background colour
myButton.pack()

root.mainloop()

