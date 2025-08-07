from tkinter import * 
from PIL import ImageTk,Image
import mysql.connector

root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("400x400")

#Connect to MySQL
mydb = mysql.connector.connect(
		host = "localhost",
		user = "root",
		passwd = "root"
	)

print(mydb)
#Create a cursor and initialise it to database
#my_cursor = mydb.cursor()

#Create database
#my_cursor.execute("CREATE DATABASE codemy")

#Test to see if database created
#my_cursor.execute("SHOW DATABASES")
#print(my_cursor)

root.mainloop()