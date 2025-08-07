from tkinter import * 
from PIL import ImageTk,Image
import requests
import json

root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("400x400")


try:
	api_request = requests.get("https://api.breathelondon.org/api/getClarityData/:siteCode/:species/:startTime/:endTime/:averaging")
	api = json.loads(api_request.content)
except Exception as e:
	api = "Error..."

myLabel = Label(root, text=api)
myLabel.pack()

root.mainloop()