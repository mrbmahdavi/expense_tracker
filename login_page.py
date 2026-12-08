import tkinter as tk
from tkinter import ttk



root = tk.Tk()
root.geometry('350x500')
root.resizable(False, False)


##################
##### Frames #####
##################


header = tk.Frame(root, bg='gray', height=100)
header.pack(side='top', fill='x')
header.pack_propagate(False)
ttk.Separator(root, orient='horizontal').pack(padx=5, pady=10, fill='x')
content = tk.Frame(root, bg='lightgray', height=330)
content.pack(fill='both', side='top')
content.pack_propagate(False)
ttk.Separator(root, orient='horizontal').pack(fill='x', padx=5, pady=10)
footer = tk.Frame(root, bg='steelblue', height=30)
footer.pack(side='bottom', fill='x')
footer.pack_propagate(False)

logged_in_frame = ttk.Frame(root)
login_failed_frame = ttk.Frame(root)

################################
##### header frame widgets #####
################################

label = ttk.Label(header, text='Expense Tracker',
                  font=('Arial', 25, 'bold'), background='gray')
label.pack(side='top', anchor='center', pady=5)
label = ttk.Label(header, text='Welcome!',
                  font=15, background='gray')
label.pack(side='top', anchor='center')

################################
##### Commands & Functions #####
################################
valid_persopns = {
    'admin': 'admin',
    'user_1':'qwerty',
    'user_2': '123456'
}
remaining_attempts = 3
def forget_user_pass_page():
    header.pack_forget()
    content.pack_forget()
def reset_remaining_try():
    global remaining_attempts
    remaining_attempts = 3
    remaining_attempt_label.config(text=f'Remaining attempts: {remaining_attempts}')
def login(event = None):
    username = username_entry.get()
    password = password_entry.get()
    if username in valid_persopns.keys() and valid_persopns[username] == password:
        forget_user_pass_page()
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
            forget_user_pass_page()
            login_failed_frame.pack()
            root.after(10_000, bring_back_everything)
    pass 
def bring_back_everything():
    login_failed_frame.pack_forget()
    header.pack(side='top', fill='x')
    header.pack_propagate(False)
    content.pack(fill='both', side='top')
    content.pack_propagate(False)
    clear()
    reset_remaining_try()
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
    header.pack(side='top', fill='x')
    header.pack_propagate(False)
    content.pack(fill='both', side='top')
    content.pack_propagate(False)
    clear()
    reset_remaining_try()
def exit(event = None):
    root.destroy()

#################################
##### content frame widgets #####
#################################

label = ttk.Label(content, text='Username', font= 27)
label.pack(anchor='nw', padx= 10, pady= 5)
username_entry = ttk.Entry(content, font=4)
username_entry.pack(anchor='nw', padx= 10, pady= 5)
label = ttk.Label(content, text='Password', font= 27)
label.pack(anchor='nw', padx= 10, pady= 5)
password_entry = ttk.Entry(content, show='*', font=4)
password_entry.pack(anchor='nw', padx= 10, pady= 5)
password_show_b = ttk.Button(content,
                             text='Show Password',
                             command=start_show_password)
password_show_b.pack(ipadx= 5, ipady= 5)
login_b= ttk.Button(content, text='Login',
                    command=login)
login_b.pack(side='left',ipadx= 8, ipady= 7, padx=10, pady=10, anchor='n')
clear_b = ttk.Button(content, text='Clear',
                     command=clear)
clear_b.pack(side='right', ipadx= 8, ipady=7, padx=10, pady=10, anchor='n')
error_label = ttk.Label(content, text=' ',
                        foreground='red')
error_label.pack(side='bottom')
remaining_attempt_label = ttk.Label(content, text=f'Remaining attempts: {remaining_attempts}')
remaining_attempt_label.pack(side='bottom')

################################
##### footer frame widgets #####
################################

label = ttk.Label(footer, text='Expense Tracker V2.1', background='steelblue')
label.pack(pady=5)

###################################
##### logged in frame widgets #####
###################################

second_welcome_label = ttk.Label(logged_in_frame, text='',
                  font=('Arial', 25, 'bold'))
second_welcome_label.pack()
label = ttk.Label(logged_in_frame, text='Login successful',
                  foreground='green')
label.pack()
logout_b = ttk.Button(logged_in_frame, text='Logout',
                      command=logout)
logout_b.pack()

#######################################
##### log in failed frame widgets #####
#######################################

label = ttk.Label(login_failed_frame, text='Too many tries, try again in 10 seconds',
                  foreground='red')
label.pack()

#################
##### Binds #####
#################
root.bind('<Escape>', exit)
content.bind('<Return>', login)

root.mainloop()



