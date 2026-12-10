

import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.geometry('600x400')

# #######################
# ## Login page Frames ##
# #######################

# login_page_header = tk.Frame(root, bg='gray')
# login_page_header.place(relx=150/600, rely=0, anchor='nw', relwidth=300/600, relheight=100/400)
# login_page_header.pack_propagate(False)
# login_page_content = tk.Frame(root, bg='darkgray')
# login_page_content.place(relx=150/600, rely=100/400, anchor='nw', relheight=270/400, relwidth=300/600)
# login_page_content.pack_propagate(False)
# login_page_footer = tk.Frame(root, bg='steelblue')
# login_page_footer.place(relx=150/600, rely=370/400, anchor='nw', relwidth=300/600, relheight=30/400)
# login_page_footer.pack_propagate(False)
# login_page_header.lift()

# ################################
# ##### login page functions #####
# ################################
# remaining_attempts = 0
# valid_persopns = {
#     'admin': 'admin',
#     'user_1':'qwerty',
#     'user_2': '123456'
# }
# remaining_attempts = 3
# def forget_user_pass_page():
#     login_page_header.pack_forget()
#     login_page_content.pack_forget()
# def reset_remaining_try():
#     global remaining_attempts
#     remaining_attempts = 3
#     remaining_attempt_label.config(text=f'Remaining attempts: {remaining_attempts}')
# def login(event = None):
#     username = username_entry.get()
#     password = password_entry.get() 
# def bring_back_everything():
#     pass
# def clear():
#     username_entry.delete(0, tk.END)
#     password_entry.delete(0, tk.END)
#     error_label.config(text=' ')
#     username_entry.focus_set()
# def start_show_password():
#     password_entry.config(show='')
#     root.after(2500, finish_show_password)
# def finish_show_password():
#     password_entry.config(show='*')
# def logout():
#     pass
# def exit(event = None):
#     root.destroy()


# ################################
# ##### header frame widgets #####
# ################################

# label1 = tk.Label(login_page_header, text='Expense Tracker',
#                   font=('Arial', 20, 'bold'), background='gray')
# label1.place(anchor='n', relx=0.5, rely=0, relheight=0.75, relwidth=1)
# label = tk.Label(login_page_header, text='Welcome!',
#                   font=15, background='gray')
# label.place(relx=0.5, rely=0.5, anchor='n', relheight=0.5, relwidth=0.75)


# #################################
# ##### content frame widgets #####
# #################################

# label = tk.Label(login_page_content, text='Username', font=('Arial', 16, 'bold'), bg='darkgray')
# label.place(relx=16/300, rely=8/270, anchor='nw', relheight=30/270, relwidth=100/300)
# username_entry = ttk.Entry(login_page_content, font=4)
# username_entry.place(relx=16/300, rely=42/270, anchor='nw', relheight=25/270, relwidth=200/300)
# label = tk.Label(login_page_content, text='Password', font=('Arial', 16, 'bold'), bg='darkgray')
# label.place(relx=16/300, rely=(8+30+4+25+6)/270, anchor='nw', relheight=30/270, relwidth=100/300)
# password_entry = ttk.Entry(login_page_content, show='*', font=4)
# password_entry.place(relx=16/300, rely=(8+30+4+25+6+30+4)/270, anchor='nw', relheight=25/270, relwidth=200/300)
# password_show_b = ttk.Button(login_page_content,
#                              text='👁',
#                              command=start_show_password)
# password_show_b.place(relx=(16+200+10)/300, rely=(8+30+4+25+6+30+4)/270, anchor='nw', relheight=25/270, relwidth=30/300)
# login_b= ttk.Button(login_page_content, text='Login',
#                     command=login)
# login_b.place(relx=16/300, rely=(8+30+4+25+6+30+4+25+16)/270, anchor='nw', relheight=25/270, relwidth=(300-16-16-10)/600)
# clear_b = ttk.Button(login_page_content, text='Clear',
#                      command=clear)
# clear_b.place(relx=(16+129+10)/300, rely=(8+30+4+25+6+30+4+25+16)/270, anchor='nw', relheight=25/270, relwidth=(300-16-16-10)/600)
# error_label = ttk.Label(login_page_content, text=' ',
#                         foreground='red', anchor='center', background='darkgray')
# error_label.place(relx=16/300, rely=(8+30+4+25+6+30+4+25+16+25+16)/270, anchor='nw', relheight=30/270, relwidth=268/300)
# remaining_attempt_label = ttk.Label(login_page_content, text=f'Remaining attempts: {remaining_attempts}', background='darkgray',
#                                     font=('Arial', 12, 'bold'), anchor='center')
# remaining_attempt_label.place(relx=150/300, rely=(8+30+4+25+6+30+4+25+16+25+16+30+9)/270, anchor='n', relheight=30/270, relwidth=268/300)

# ################################
# ##### footer frame widgets #####
# ################################

# label = ttk.Label(login_page_footer, text='Expense Tracker V4.0', background='steelblue', anchor='center')
# label.place(relx=0.25, rely=5/30, anchor='nw', relheight=2/3, relwidth=0.5)

########################
## person page Frames ##
########################

person_page_header = tk.Frame(root, bg='steelblue', height=40)
person_page_header.place(relx=0, rely=0, anchor='nw', relwidth=1, relheight=0.1)
person_page_footer = tk.Frame(root, height=25, bg='steelblue')
person_page_footer.place(relx=0, rely=0.9375, anchor='nw', relwidth=1, relheight=0.0625)
person_page_sidebar = tk.Frame(root, bg='lightgray', width= 150)
person_page_sidebar.place(relx=0, rely=0.1, anchor='nw', relwidth=0.25, relheight=345/400)
person_page_sidebar.pack_propagate(False)
person_page_overview = tk.Frame(root, bg='darkgray', height=140)
person_page_overview.place(relx=0.25, rely=0.1, anchor='nw', relwidth=0.75, relheight=140/400)
person_page_add_expense_frame = tk.Frame(root, bg='skyblue', height=205)
person_page_add_expense_frame.place(relx=0.25, rely=180/400, anchor='nw', relwidth=0.75, relheight=205/400)
person_page_footer.lift()






























root.mainloop()