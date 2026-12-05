import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title('Expense Tracker!')
root.geometry('390x500')
root.resizable(False, False)

# Frames
header_frame = ttk.Frame(root)
body_frame = ttk.Frame(root)
footer_frame = ttk.Frame(root)

header_frame.pack()
body_frame.pack()
footer_frame.pack()

# Functions
def exit():
    root.destroy()

def request_login(event = None): # Try to delete 'event = None' see what happens
    from datetime import datetime
    print(f"Login requested at {datetime.now()}")

# Header widgets
label = ttk.Label(header_frame, text='Expense Tracker')
label.pack()
label = ttk.Label(header_frame, text='Welcome back')
label.pack()

# Body widgets
label = ttk.Label(body_frame, text='Username')
label.pack()
entry = ttk.Entry(body_frame, textvariable='Enter Username')
entry.pack()
label = ttk.Label(body_frame, text='Password')
label.pack()
entry = ttk.Entry(body_frame, textvariable='Enter Password')
entry.pack()

# Footer wodget
button = ttk.Button(footer_frame, text='Login', command= request_login)
button.pack()
root.bind("<Return>", request_login)
button = ttk.Button(footer_frame, text='Exit', command= exit)
button.pack()
label = ttk.Label(footer_frame, text='Expense Tracker | Version 1.0')
label.pack()


root.mainloop()