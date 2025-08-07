from tkinter import * 
from PIL import ImageTk,Image
import numpy as np
import matplotlib.pyplot as plt

root = Tk()
root.title('CS summer programming')
root.iconbitmap('C:/Users/tamra/OneDrive/Documents/Python GUI/Images/btg-logo.ico')
root.geometry("400x200")


#Make a graph
def histograph():
	house_prices = np.random.normal(200000, 25000, 5000)
	plt.hist(house_prices, 50) #hist is histogram #50 bins = how many plots
	plt.show()

def piegraph():
	house_prices = np.random.normal(200000, 25000, 5000)
	plt.pie(house_prices)
	plt.show()

my_button = Button(root, text="Graph it!", command=histograph)
my_button.pack()

my_button2 = Button(root, text="Graph it!!", command=piegraph)
my_button2.pack()

#https://matplotlib.org/stable/plot_types/index
#WEBSITE with different plot types and how to code them


root.mainloop()