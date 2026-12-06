import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry('500x500')
root.resizable(False, False)
expenses = []
def do_the_math():
    average = sum(expenses) / len(expenses)
    average_showing_label.config(text=f"Average: €{average:.2f}")
    expense_count_showing_label.config(text=len(expenses))
    total_expenses_showing_label.config(text=f'€ {sum(expenses)}')
def add_expense(event= None):
    global expenses
    try:
        expense = float(expense_entry.get())
        if expense <= 0:
            error_label.config(text='Enter Positive non Zero number!',
                               font= 15,
                               foreground='red')
            expense_entry.focus_set()
            expense_entry.selection_range(0, tk.END)
            return
        else:
            expenses.append(expense)
            average = sum(expenses) / len(expenses)
            do_the_math()
            expense_entry.delete(0, tk.END)
            expense_entry.focus_set()
            undo_button.config(state='normal')

    except:
        error_label.config(text='Enter valid number!',
                        font= 15,
                        foreground='red')
        expense_entry.focus_set()
        expense_entry.selection_range(0, tk.END)

def reset():
    global expenses
    expenses = []
    expense_count_showing_label.config(text='0')
    total_expenses_showing_label.config(text='€0.00')
    average_showing_label.config(text='Average: €0.00')
    error_label.config(text=' ')
    undo_button.config(state='disable')
    expense_entry.delete(0, tk.END)
def undo():
    global expenses
    if len(expenses) >1:
        expenses.pop(-1)
        do_the_math()
    else:
        reset_button.invoke()

label = ttk.Label(root, text='Expense Calculator V1.0',
                  font= ("Arial",20, 'bold'))
label.pack()
label = ttk.Label(root, text='Expense Count',
                  font= 20)
label.pack()
expense_count_showing_label = ttk.Label(root,
                                        text='0',
                                        font=20)
expense_count_showing_label.pack()
label = ttk.Label(root, text='Total Expenses',
                  font= 20)
label.pack()
total_expenses_showing_label = ttk.Label(root,
                                         text='€0.00',
                                         font=20)
total_expenses_showing_label.pack() 
ttk.Separator(root, orient='horizontal').pack(fill="x", padx=10, pady=5)
label = ttk.Label(root, text='Expense amount (€)')
label.pack()
expense_entry = ttk.Entry(root)
expense_entry.pack()
add_expense_button = ttk.Button(root, text='Add Expense',
                                command=add_expense)
add_expense_button.pack()
reset_button = ttk.Button(root, text='Reset',
                          command=reset)
reset_button.pack()
undo_button = ttk.Button(root, text='Undo Last',
                         command=undo, state='disable')
undo_button.pack()
ttk.Separator(root, orient='horizontal').pack(padx=10, pady=5, fill='x')
average_showing_label = ttk.Label(root, text='Average: €0.00')
average_showing_label.pack()
error_label = ttk.Label(root, text=' ')
error_label.pack()
root.bind('<Return>', add_expense)
                                  
root.mainloop()