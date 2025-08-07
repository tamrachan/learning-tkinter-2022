from tkinter import * 
from PIL import ImageTk,Image
import sqlite3

root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("400x400")

#Create a database or connect to one
conn = sqlite3.connect('address_book.db') # conn is short for connection

#Create cursor
c = conn.cursor() #c is for cursor

#Create table
'''
c.execute(""" CREATE TABLE addresses(
		first_name text,
		last_name text,
		address text,
		city text,
		country text,
		postcode integer
		)""")
'''
 #Create submit function for database
 def submit():
 	#Create a database or connect to one
	conn = sqlite3.connect('address_book.db') # conn is short for connection
	#Create cursor
	c = conn.cursor() #c is for cursor
	
	#Insert into table
	c.execute("INSERT INTO addresses VALUES (:f_name, :l_name, :address, :city, :country, :postcode)",
		{
			'f_name': f_name.get(),
			'l_name': l_name.get(),
			'address': address.get(),
			'city': city.get(),
			'country': country.get(),
			'postcode': postcode.get()
		})

	#Commit Changes
	conn.commit()
	#Close Connection
	conn.close()

 	#Clear text boxes
 	f_name.delete(0, END)
 	l_name.delete(0, END)
 	address.delete(0, END)
 	city.delete(0, END)
 	country.delete(0, END)
 	postcode.delete(0, END)




#Create Text Boxes
f_name = Entry(root, width=30)
f_name.grid(row=0, column=1, padx=20)
l_name = Entry(root, width=30)
l_name.grid(row=1, column=1)
address = Entry(root, width=30)
address.grid(row=2, column=1)
city = Entry(root, width=30)
city.grid(row=3, column=1)
country = Entry(root, width=30)
country.grid(row=4, column=1)
postcode = Entry(root, width=30)
postcode.grid(row=5, column=1)

#Create text box labels
f_name_label = Label(root, text="First Name")
f_name_label.grid(row=0, column=0)
l_name_label = Label(root, text="Last Name")
l_name_label.grid(row=1, column=0)
address_label = Label(root, text="Address")
address_label.grid(row=2, column=0)
city_label = Label(root, text="City")
city_label.grid(row=3, column=0)
country_label = Label(root, text="Country")
country_label.grid(row=4, column=0)
postcode_label = Label(root, text="Postcode")
postcode_label.grid(row=5, column=0)

#Create Submit button

submit_btn = Button(root, text="Add Record To Database", command=submit)
submit_btn.grid(row=6, column=0, columnspan=2, pady=10, padx=10, ipadx=100)




#Commit Changes
conn.commit()

#Close Connection
conn.close()


root.mainloop()