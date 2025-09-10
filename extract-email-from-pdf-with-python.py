#import mudules
import re
from pypdf import PdfReader
import tkinter as tk 
from tkinter import filedialog
#choose path with tkinter
root = tk.Tk()
root.withdraw()
file_path =filedialog.askopenfilename()
#read path 
reader = PdfReader(file_path)
#get pages number from user
user_say_page = int(input("choose page please : "))
#the pages start 0 so we subtract one.
user_say_page_key = user_say_page-1
#get page
page = reader.pages[user_say_page_key]
#extracting text from pdf 
text = page.extract_text()
#use regex for extracting just email
result = re.findall(r'[\w.+-]+@[\w-]+\.[\w.-]+',text)
#Removing emails from a list with a one-line for and print 
for i in result : print(i)