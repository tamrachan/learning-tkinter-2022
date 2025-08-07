from tkinter import * 
from PIL import ImageTk,Image

root = Tk()
root.title('Icon')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/moon.ico')

#define image
my_img1 = ImageTk.PhotoImage(Image.open("Images/guy1.jpg"))
my_img2 = ImageTk.PhotoImage(Image.open("Images/guy2.jpg"))
my_img3 = ImageTk.PhotoImage(Image.open("Images/guy3.jpg"))
my_img4 = ImageTk.PhotoImage(Image.open("Images/guy4.jpg"))
my_img5 = ImageTk.PhotoImage(Image.open("Images/guy5.jpg"))


image_list = [my_img1, my_img2, my_img3, my_img4, my_img5]

status = Label(root, text="Image 1 of " + str(len(image_list)), bd=1, relief=SUNKEN, anchor=E) #E is east


#add image to screen
my_label = Label(image=my_img1)
my_label.grid(row=0, column=0, columnspan=3)


def forward(img_num):
	global my_label
	global button_forward
	global button_back

	my_label.grid_forget() #gets rid of image on screen
	my_label = Label(image = image_list[img_num -1])
	button_forward = Button(root, text=">>", command=lambda: forward(img_num+1))
	button_back = Button(root, text="<<", command=lambda: back(img_num-1))
	
	if img_num == 5:
		button_forward = Button(root, text=">>", state=DISABLED)

	my_label.grid(row=0, column=0, columnspan=3)
	button_back.grid(row=1, column=0)
	button_forward.grid(row=1, column=2)

	status = Label(root, text="Image " + str(img_num) + " of " + str(len(image_list)), bd=1, relief=SUNKEN, anchor=E) #E is east
	status.grid(row=2,column=0, columnspan=3, sticky=W+E)


def back(img_num):
	global my_label
	global button_forward
	global button_back

	my_label.grid_forget()
	my_label = Label(image = image_list[img_num -1])
	button_forward = Button(root, text=">>", command=lambda: forward(img_num+1))
	button_back = Button(root, text="<<", command=lambda: back(img_num-1))

	if img_num == 1:
		button_back = Button(root, text="<<", state=DISABLED)

	my_label.grid(row=0, column=0, columnspan=3)
	button_back.grid(row=1, column=0)
	button_forward.grid(row=1, column=2)
	
	#Update status bar
	status = Label(root, text="Image " + str(img_num) + " of " + str(len(image_list)), bd=1, relief=SUNKEN, anchor=E) #E is east
	status.grid(row=2,column=0, columnspan=3, sticky=W+E)

#buttons - back, forward and exit
button_back = Button(root, text="<<", command=back, state=DISABLED)
button_exit = Button(root, text="Exit Program", command=root.quit)
button_forward = Button(root, text=">>", command=lambda: forward(2))

button_back.grid(row=1, column=0)
button_exit.grid(row=1, column=1)
button_forward.grid(row=1, column=2, pady=10)

status.grid(row=2,column=0, columnspan=3, sticky=W+E)

root.mainloop()