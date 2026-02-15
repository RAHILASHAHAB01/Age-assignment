import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        birth_date = entry_date.get()
        datetime.strptime(birth_date, '%Y-%m-%d')  # validate date format
        today = datetime.today()
        birth = datetime.strptime(birth_date, '%Y-%m-%d')
        age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
        months = (today.year - birth.year) * 12 + today.month - birth.month - (today.day < birth.day)
        days = (today - birth).days
        result_label.config(text=f"Age: {age} years\nMonths: {months}\nDays: {days}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Enter date in YYYY-MM-DD format.")

# GUI setup
root = tk.Tk()
root.title("Age Calculator")

label = tk.Label(root, text="Enter birthdate (YYYY-MM-DD):")
label.pack()

entry_date = tk.Entry(root)
entry_date.pack()

calc_button = tk.Button(root, text="Calculate Age", command=calculate_age)
calc_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()