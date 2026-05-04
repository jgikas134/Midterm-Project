from tkinter import *
from PIL import ImageTk, Image
import pandas as pd
import csv

# -------------------------
# Window setup
# -------------------------
root = Tk()
root.title("CCSU Mobile App")
root.geometry("650x500")
root.resizable(0, 0)
root.configure(bg="light blue")

# -------------------------
# Make white in logo transparent and show it
# -------------------------
img = Image.open("logo1.png")

try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

img = img.convert("RGBA")
data1 = img.getdata()
newData = []

for item in data1:
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)
img.save("transparent.png")

logo = Image.open("transparent.png")
logo = ImageTk.PhotoImage(logo)
logoLabel = Label(root, image=logo, bg="light blue")
logoLabel.place(x=10, y=10)

# -------------------------
# Read CSV file
# -------------------------
data = pd.read_csv("examfile.csv", encoding="latin1", engine="python", on_bad_lines="skip", quoting=csv.QUOTE_NONE)

# -------------------------
# Label used to display results
# -------------------------
lb = Label(root, text="", justify="left", bg="light blue", anchor="nw")
lb.place(x=200, y=170)

# -------------------------
# Show one column from CSV
# -------------------------
def show_data(column_name):
    values = data[column_name].dropna().astype(str).tolist()
    lb.config(text="\n".join(values))

# -------------------------
# Button 1: Calendar
# -------------------------
def calendar():
    show_data("CalendarDate")

# -------------------------
# Button 2: Buildings
# -------------------------
def buildings():
    show_data("Buildings")

# -------------------------
# Button 3: Faculty
# -------------------------
def faculty():
    show_data("FacultyName")

# -------------------------
# Buttons
# -------------------------
button1 = Button(root, text="Calendar", command=calendar, bg="light green")
button1.place(x=50, y=120)

button2 = Button(root, text="Buildings", command=buildings, bg="light green")
button2.place(x=150, y=120)

button3 = Button(root, text="Faculty", command=faculty, bg="light green")
button3.place(x=250, y=120)

mainloop()