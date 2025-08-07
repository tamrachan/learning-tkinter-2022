from tkinter import * 
from PIL import ImageTk,Image

root = Tk()
root.title('Flashcards')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("500x500")

#Create state flashcard function
def states():
	#Hide previous frames
	hide_all_frames()
	state_frame.pack(fill="both", expand=1)
	my_label = Label(state_frame, text="States").pack()

#Create state capital flashcards function
def state_capitals():
	hide_all_frames()
	state_capitals_frame.pack(fill="both", expand=1)
	my_label = Label(state_capitals_frame, text="Capitals").pack()

#Hide all previous frames
def hide_all_frames():
	#Loop through and destroy all children in previous frames
	for widget in state_frame.winfo_children():
		widget.destroy()

	for widget in state_capitals_frame.winfo_children():
		widget.destroy()

	state_frame.pack_forget()
	state_capitals_frame.pack_forget()



#Create our menu
my_menu = Menu(root)
root.config(menu=my_menu)

#Create Geography menu items
states_menu = Menu(my_menu)
my_menu.add_cascade(label="Geography", menu=states_menu)
states_menu.add_command(label="States", command=states)
states_menu.add_command(label="State Capitals", command=state_capitals)
states_menu.add_separator()
states_menu.add_command(label="Exit", command=root.quit)


#Create our frames
state_frame = Frame(root, width=500, height=500)
state_capitals_frame = Frame(root, width=500, height=500)





root.mainloop()