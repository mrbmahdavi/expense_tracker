import tkinter as tk
from tkinter import ttk
from tkinter.ttk import Button, Label, Frame

root = tk.Tk()
root.geometry('600x400')
root.resizable(False, False)
root.title('Main page')


############
## Frames ##
############

header = tk.Frame(root, bg='steelblue', height=40)
header.pack(side='top', fill='x')
footer = tk.Frame(root, height=25, bg='steelblue')
footer.pack(side='bottom', fill='x')
sidebar = tk.Frame(root, bg='lightgray', width= 150)
sidebar.pack(side='left', fill='both')
sidebar.pack_propagate(False)
overview = tk.Frame(root, bg='darkgray', height=140)
overview.pack(side='top', fill='both')
add_expense_frame = tk.Frame(root, bg='skyblue', height=205)
add_expense_frame.pack(fill='both')

###############
## Functions ##
###############
expenses = []
def get_total_sum(expenses = expenses):
    sum_of_amounts = 0
    for expense in expenses:
        sum_of_amounts += expense['Amount']
    return sum_of_amounts




def add_new_expense(event=None):
    try:
        if cat_entry.get() and name_entry.get() and amount_entry.get() and float(amount_entry.get())>0:
            new_expense = {}
            new_expense['Category'] = cat_entry.get()
            new_expense['Name'] = name_entry.get()
            new_expense['Amount'] = float(amount_entry.get())
            global expenses
            expenses.append(new_expense)
            total_label.config(text=f'Total\n\n€{get_total_sum()}')
            avg = get_total_sum()/len(expenses)
            average_label.config(text=f'Average\n\n€{avg:.2f}')
            count_label.config(text=f'Count\n\n{len(expenses)}')
            cat_entry.delete(0, tk.END)
            name_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)
        else:
            return
    except:
        return
    
def exit(event=None):
    root.destroy()
##########################
## Header frame widgets ##
##########################


header.grid_propagate(False)
header.rowconfigure(0, weight=1)
for i in range(14):
    header.columnconfigure(i, weight=1)
label = tk.Label(header, bg='steelblue', font=('Arial', 20, 'bold'), text='Expense Tracker')
label.grid(row=0, column=0)
label = tk.Label(header, bg='steelblue', font=18, text='Admin')
label.grid(row=0, column=12)

##########################
## Footer frame widgets ##
##########################

footer.rowconfigure(0, weight=1)
footer.columnconfigure(0, weight=1)

label = tk.Label(footer, bg='steelblue', font=('Arial', 14), text='Version 4.0')
label.grid(row=0, column=0)

###########################
## sidebar frame widgets ##
###########################

sidebar.columnconfigure(0, weight=1)
for i in range(8):
    sidebar.rowconfigure(i, weight=1)

for b in ['Dashboard', 'Expenses','Reports','Settings','Logout']:
    b = tk.Button(sidebar, text=b, font=15)
    b.grid(padx= 10, pady=2, ipadx= 6, ipady=3)

############################
## overview frame widgets ##
############################
overview.grid_propagate(False)
overview.rowconfigure(0, weight=1)
overview.rowconfigure(1, weight=4)
for i in range(12):
    overview.columnconfigure(i, weight=1)

label = tk.Label(overview, text='Overview', font=('Arial', 17,'bold'), bg='darkgray')
label.grid(row=0, column=0)
total_label = tk.Label(overview, bg='white', font=15, text=f'Total\n\n€0')
total_label.grid(row=1, column=1, columnspan=3, sticky='nsew', padx=5, pady=5)
count_label = tk.Label(overview, bg='white', font=15, text=f'Count\n\n0')
count_label.grid(row=1, column=4, columnspan=3, sticky='nsew', padx=5, pady=5)
average_label = tk.Label(overview, bg='white', font=15, text=f'Average\n\n€0')
average_label.grid(row=1, column=7, columnspan=3, sticky='nsew', padx=5, pady=5)

###############################
## add_expense frame widgets ##
###############################
add_expense_frame.grid_propagate(False)
for i in range(5):
    add_expense_frame.rowconfigure(i, weight=1)
add_expense_frame.columnconfigure(0, weight=1)
add_expense_frame.columnconfigure(1, weight=4)

label = tk.Label(add_expense_frame, text='Add Expense', font=('Arial', 17,'bold'), bg='skyblue')
label.grid(row=0, column=0, columnspan=2, sticky='nsew')
for i,r in zip(['Name', 'Amount', 'Category'], [1,2,3]):
    label = tk.Label(add_expense_frame, text=i, font=15, bg='skyblue')
    label.grid(row=r, column=0, padx=5, pady=5, sticky='nsew')

name_entry = tk.Entry(add_expense_frame)
name_entry.grid(row=1, column=1, sticky='nsew', padx=5, pady=8)
amount_entry = tk.Entry(add_expense_frame)
amount_entry.grid(row=2, column=1, sticky='nsew', padx=5, pady=8)
cat_entry = tk.Entry(add_expense_frame)
cat_entry.grid(row=3, column=1, sticky='nsew', padx=5, pady=8)
add_expense_button = tk.Button(add_expense_frame, text='Add Expense', font=6, command=add_new_expense)
add_expense_button.grid(row=4, column=0, columnspan=2, sticky='nsew', padx=8, pady=8)


###########
## Binds ##
###########

root.bind('<Return>',add_new_expense)
root.bind('<Escape>', exit)

root.mainloop()
