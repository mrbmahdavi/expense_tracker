import tkinter as tk
from tkinter import ttk

valid_persopns = {
    'admin': 'admin',
    'user_1':'qwerty',
    'user_2': '123456'
}
remaining_attempts = 3
root = tk.Tk()
root.geometry('350x500')
root.resizable(False, False)

user_pass_frame = ttk.Frame(root)
logged_in_frame = ttk.Frame(root)
login_failed_frame = ttk.Frame(root)
user_pass_frame.pack()

def login(event = None):
    username = username_entry.get()
    password = password_entry.get()
    if username in valid_persopns.keys() and valid_persopns[username] == password:
        user_pass_frame.pack_forget()
        second_welcome_label.config(text=f'Welcome, {username}')
        logged_in_frame.pack()
    else:
        error_label.config(text='Invalid username or password',
                           foreground='red')
        global remaining_attempts
        remaining_attempts -= 1
        if remaining_attempts > 0:
            remaining_attempt_label.config(text=f'Remaining attempts: {remaining_attempts}')
        else:
            user_pass_frame.pack_forget()
            login_failed_frame.pack()
            # root.after(10_000, bring_back_everything()) This doesn't work :(
def bring_back_everything():
    login_failed_frame.pack_forget()
    user_pass_frame.pack()
    clear()
    global remaining_attempts
    remaining_attempts = 3
    remaining_attempt_label.config(text=f'Remaining attempts: {remaining_attempts}')
def clear():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    error_label.config(text=' ')
    username_entry.focus_set()
def start_show_password():
    password_entry.config(show='')
    root.after(2500, finish_show_password)
def finish_show_password():
    password_entry.config(show='*')
def logout():
    logged_in_frame.pack_forget()
    user_pass_frame.pack()
    clear()
def exit(event = None):
    root.destroy()


label = ttk.Label(user_pass_frame, text='Expense Tracker V2.0')
label.pack()
label = ttk.Label(user_pass_frame, text='Expense Tracker',
                  font=('Arial', 25, 'bold'))
label.pack()
ttk.Separator(user_pass_frame, orient='horizontal').pack(fill='x',
                                              padx=10, pady=5)
label = ttk.Label(user_pass_frame, text='Username')
label.pack()
username_entry = ttk.Entry(user_pass_frame)
username_entry.pack()
label = ttk.Label(user_pass_frame, text='Password')
label.pack()
password_entry = ttk.Entry(user_pass_frame, show='*')
password_entry.pack()
password_show_b = ttk.Button(user_pass_frame,
                             text='Show Password',
                             command=start_show_password)
password_show_b.pack()
ttk.Separator(user_pass_frame, orient='horizontal').pack(fill='x',
                                              padx=10, pady=5)
login_b= ttk.Button(user_pass_frame, text='Login',
                    command=login)
login_b.pack()
clear_b = ttk.Button(user_pass_frame, text='Clear',
                     command=clear)
clear_b.pack()
error_label = ttk.Label(user_pass_frame, text=' ',
                        foreground='red')
error_label.pack()
remaining_attempt_label = ttk.Label(user_pass_frame, text=f'Remaining attempts: {remaining_attempts}')
remaining_attempt_label.pack()

second_welcome_label = ttk.Label(logged_in_frame, text='',
                  font=('Arial', 25, 'bold'))
second_welcome_label.pack()
label = ttk.Label(logged_in_frame, text='Login successful',
                  foreground='green')
label.pack()
logout_b = ttk.Button(logged_in_frame, text='Logout',
                      command=logout)
logout_b.pack()
label = ttk.Label(login_failed_frame, text='Too many tries, try again in 10 seconds',
                  foreground='red')
label.pack()

root.bind('<Escape>', exit)
root.bind('<Return>', login)

root.mainloop()