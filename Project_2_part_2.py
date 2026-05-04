from tkinter import *
from PIL import ImageTk, Image
import pandas as pd
import csv

# -------------------------
# Window setup
# -------------------------
root = Tk()
root.title("CCSU Mobile App")
root.geometry("500x500")
root.resizable(0, 0)
root.configure(bg="light blue")

# -------------------------
# Make white in logo transparent and show it
# -------------------------
img = Image.open("logo2.png")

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
logoLabel.place(x=1, y=1)

# -------------------------
# Read CSV file
# -------------------------
data = pd.read_csv("examfile.csv", encoding="latin1", engine="python", on_bad_lines="skip", quoting=csv.QUOTE_NONE)

# -------------------------
# Label used to display results
# -------------------------
lb = Label(root, justify="left", bg="light blue", anchor="w")
lb.place(x=110, y=190)

# -------------------------
# Button 1 function
# -------------------------
def calendar():
    df = pd.DataFrame(data, columns=["CalendarDate"])
    selected_rows = df[~df["CalendarDate"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=110, y=190)

# -------------------------
# Button 2 function
# -------------------------
def buildings():
    df = pd.DataFrame(data, columns=["Buildings"])
    selected_rows = df[~df["Buildings"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=110, y=190)

# -------------------------
# Button 3 function
# -------------------------
def faculty():
    df = pd.DataFrame(data, columns=["FacultyName"])
    selected_rows = df[~df["FacultyName"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=110, y=190)

# -------------------------
# Button 4 function
# -------------------------
def school_of_business():
    text1 = "School of Business Departments:\n- Accounting\n- Finance\n- Management & Organization\n- Marketing\n- Management Information Systems (MIS)\n- Business Analytics"
    lb.config(text=text1)
    lb.place(x=110, y=190)

# -------------------------
# Button 5 function
# -------------------------
def mis_department():
    text2 = "MIS Department Core Courses:\n- Intro to MIS\n- Databases Management\n- Systems Analysis & Design\n- Business Analytics / Data Visualization\n- Network & Information Security\n- Project Management"
    lb.config(text=text2)
    lb.place(x=110, y=190)

# -------------------------
# Buttons
# -------------------------
button1 = Button(root, text="Calendar", command=calendar, bg="blue", fg="black")
button1.place(x=50, y=110)

button2 = Button(root, text="Buildings", command=buildings, bg="blue", fg="black")
button2.place(x=130, y=110)

button3 = Button(root, text="Faculty", command=faculty, bg="blue", fg="black")
button3.place(x=220, y=110)

button4 = Button(root, text="School of Business", command=school_of_business, bg="blue", fg="black")
button4.place(x=50, y=145)

button5 = Button(root, text="MIS Department", command=mis_department, bg="blue", fg="black")
button5.place(x=190, y=145)

mainloop()