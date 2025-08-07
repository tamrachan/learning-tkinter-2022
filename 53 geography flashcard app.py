from tkinter import * 
from PIL import ImageTk,Image
from random import randint

root = Tk()
root.title('Flashcards')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("500x500")

def state_answer():
	return



#Create state flashcard function
def states():
	#Hide previous frames
	hide_all_frames()
	state_frame.pack(fill="both", expand=1)
	#my_label = Label(state_frame, text="States").pack()

	#Create list pf state names
	our_states = ['alabama', 'alaska', 'arizona', 'arkansas', 'california', 'colorado', 'conneticut', 'deleware', 'florida', 'georgia', 'hawaii', 'idaho', 'illinois', 'indiana', 'iowa', 'kansas', 'kentucky', 'louisiana', 'maine', 'maryland', 'massachusetts', 'michigan', 'minnesota', 'mississippi', 'missouri', 'montana', 'nebraska', 'nevada', 'new hampshire', 'new jersey', 'new mexico', 'new york', 'north carolina', 'north dakota', 'ohio', 'oklahoma', 'oregon', 'pennsylvania', 'rhode island', 'south carolina', 'south dakota', 'tennessee', 'texas', 'utah', 'vermont', 'virginia', 'washington', 'west verginia', 'wisconsin', 'wyoming']
	
	#Generate random number
	rando = randint(0, len(our_states)-1)
	state="C:/Users/tamra/OneDrive/Documents/Python GUI/Images/US state flags/" + our_states[rando] + ".png"

	#Create our state flags
	global state_image
	state_image = ImageTk.PhotoImage(Image.open(state))
	show_state = Label(state_frame, image=state_image).pack(pady=15)
	
	global answer_input
	answer_input = Entry(state_frame, font=("Helvetica", 18)).pack(pady=15)

	rando_button = Button(state_frame, text="Pass", command=states).pack(pady=10)
	answer_button = Button(state_frame, text="Answer", command=state_answer).pack(pady=5)
	

	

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