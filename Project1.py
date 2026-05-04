from tkinter import *

# Window setup
root = Tk()
root.title("Student LetterGrade Application")
root.geometry("400x350")
root.configure(bg="light blue")

# Input labels and entries
label1 = Label(root, text="Enter Test Score 1", bg="light blue")
label1.pack()
entry1 = Entry(root)
entry1.pack()

label2 = Label(root, text="Enter Test Score 2", bg="light blue")
label2.pack()
entry2 = Entry(root)
entry2.pack()

label3 = Label(root, text="Enter Test Score 3", bg="light blue")
label3.pack()
entry3 = Entry(root)
entry3.pack()

# Output label
lb = Label(root, text="", bg="light blue", justify="left")
lb.pack(pady=10)

# Average function
def average_score():
    score1 = float(entry1.get())
    score2 = float(entry2.get())
    score3 = float(entry3.get())

    scores = [score1, score2, score3]

    total = 0
    for score in scores:
        total = total + score

    average = total / len(scores)
    lb.config(text="Average Score: " + str(round(average, 2)))

# Letter grade function

def letter_grade():
    score1 = float(entry1.get())
    score2 = float(entry2.get())
    score3 = float(entry3.get())

    scores = [score1, score2, score3]

    total = 0
    for score in scores:
        total = total + score

    average = total / len(scores)

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    lb.config(text="Letter Grade: " + grade)

# Highest score function

def highest_score():
    score1 = float(entry1.get())
    score2 = float(entry2.get())
    score3 = float(entry3.get())

    scores = [score1, score2, score3]

    highest = scores[0]
    for score in scores:
        if score > highest:
            highest = score

    lb.config(text="Highest Score: " + str(highest))

# Buttons
button1 = Button(root, text="Average", command=average_score)
button1.pack(pady=5)

button2 = Button(root, text="Letter Grade", command=letter_grade)
button2.pack(pady=5)

button3 = Button(root, text="Highest Score", command=highest_score)
button3.pack(pady=5)

root.mainloop()