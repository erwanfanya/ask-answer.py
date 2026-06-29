from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Quiz App")
root.geometry("400x500")

score = 0
question = 1

question_label = Label(root, font=("Arial", 14))
question_label.pack(pady=20)

question_2 = Label(root, font=("Arial",14))
question_2.pack(pady=20)

question_3 = Label(root, font=("Arial",14))
question_3.pack(pady = 10)
answer_entry = Entry(root)
answer_entry.pack()

def next_question():
    global question, score

    answer = answer_entry.get().lower()

    if question == 1:

        if answer == "paris":
            score += 1

        question = 2
        question_2.config(text="Question 2\nwhat is the capital of indonesia?")
        answer_entry.delete(0, END)

    elif question == 2:

        if answer == "jakarta":
            score += 1

        question = 3
        question_3.config(text="Question 3\nWhat data type stores True or False?")
        answer_entry.delete(0, END)

    elif question == 3:

        if answer == "boolean":
            score += 1

        messagebox.showinfo("Quiz Finished", f"Your Score: {score}/3")
        root.destroy()

question_label.config(text="Question 1\nWhat is the capital of France?")



Button(root, text="Next", command=next_question).pack(pady=20)

root.mainloop()