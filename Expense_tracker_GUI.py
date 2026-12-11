

import tkinter as tk
from tkinter import ttk

# (((((((((((((((((((((((( ))))))))))))))))))))))))
# (((((((((((((((((((  Back End )))))))))))))))))))
# (((((((((((((((((((((((( ))))))))))))))))))))))))


#################
#### Classes ####
#################

class Person:

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.action_log = [] # add all the actions the person does to this list for security. action + time of action + result of action
                             # add the ability to export the actions as csv file

    def describe_person(self):
        return f"This persons username is '{self.username}' and password is '{self.password}'."

class User(Person):

    def __init__(self, username, password):
        super().__init__(username, password)
        self.expenses = []


class Admin(Person):
    
    def __init__(self, username, password):
        super().__init__(username, password)

initial_user = User(username='user_1', password='qwerty')
initial_admin = Admin(username='admin', password='admin')
persons = {
    'user_1': initial_user,
    'admin': initial_admin
} # maps person to their user/admin object.

#################################################
#### Functions and loops concerning the user ####
#################################################


def calculate_sum_and_num_of_expenses(username):
    sum_of_expenses = 0
    for dic in persons[username].expenses:
        sum_of_expenses += dic['Price'] * dic['Amount']
    num_of_expenses = len(persons[username].expenses)
    return sum_of_expenses, num_of_expenses

def my_argmax(a_list_of_numbers):
    max_0 = 0
    argmax_0 = None
    for index, number in enumerate(a_list_of_numbers):
        if max_0 < number:
            max_0 = number
            argmax_0 = index
    return argmax_0

def add_new_expense(username):
    """
    Adds new expense to the expenses list of the given username.
    """
    new_expense = {}
    try:
        new_category = input("Where did you spend the money?: ")
        if not new_category.replace(" ", "").isalpha():
            raise ValueError
        new_price = float(input("How much did you spend?(per item): "))
        if new_price <= 0:
            raise ValueError 
        new_amount = int(input("How many did you buy?: "))
        if new_amount < 0:
            raise ValueError
    except ValueError:
        print("Enter valid Information!")
    else:
        persons[username].expenses.append({
            'Category': new_category,
            'Price': new_price,
            'Amount': new_amount
            })
        print('New Expence added!')

def show_previous_expences(username):
    if persons[username].expenses:
        print("Previous Expences:")
        print()
        for i, ex in enumerate(persons[username].expenses, start = 1):
            print(f"Expense No. {i}: Is in category {ex['Category']}. You baught {ex['Amount']} for {ex['Price']}.\n")
    else:
        print("You don't have any expenses yet!")

def see_the_stats(username):
    if persons[username].expenses:
        sum_of_expenses_without_amount = 0
        max_expense = 0
        min_expense = 10**80 

        sum_of_expenses, num_of_expenses = calculate_sum_and_num_of_expenses(username)
        
        for dic in persons[username].expenses:
            sum_of_expenses_without_amount += dic['Price']
            for key, value in dic.items():
                if key == "Price" and value >= max_expense:
                    max_expense = value 
                if key == "Price" and value < min_expense:
                    min_expense = value
        prices = []
        for dic in persons[username].expenses:
            prices.append(dic['Price'])

                            
        print(f"1. The sum of expenses are: {round(sum_of_expenses, 3)}.")
        print(f"2. The number of the expenses are: {num_of_expenses}.")
        print(f"3. The average of expenses are: {sum_of_expenses_without_amount / num_of_expenses}.")
        print(f"4. The most expensive item is {persons[username].expenses[my_argmax(prices)]}.")
        print(f"5. The Cheapest item is {min_expense}.")
    else:
        print("You don't have any expenses yet!")

def set_a_max_budget(username):
    try:
        new_budget = float(input("What is your current budget?: "))
        sum_of_expenses, _ = calculate_sum_and_num_of_expenses(username)

        if sum_of_expenses == new_budget:
            print("Your ends meet tight! Your spending exactly as much as you want!")
        elif sum_of_expenses > new_budget:
            print("Your ends doesn't meet! you are spending money more than you should!")
            print(f"Your spending this much more: {round(sum_of_expenses - new_budget, 3)}")
        elif sum_of_expenses < new_budget:
            print(f"You have room to breath! You can spend {round(new_budget - sum_of_expenses, 3)} more.")
    except ValueError:
        print("Enter valid budget number!")

def delete_an_expense(username):
    if persons[username].expenses:
        all_categories = []
        for dic in persons[username].expenses:
            all_categories.append(dic['Category'])    
        print("These are your expenses:")
        for i,dic in enumerate(persons[username].expenses, start = 1):
            print(f"Expense {i}: Is in category {dic['Category']}. You baught {dic['Amount']} for {dic['Price']}.\n")

        try: 
            which_expense_to_delete = int(input(f"Which expense should I delete?:(enter integer between [1 and {len(persons[username].expenses)}]): "))
            if which_expense_to_delete not in [i+1 for i in range(len(persons[username].expenses))]:
                raise ValueError("Enter valid expense number")
            else:
                persons[username].expenses.remove(persons[username].expenses[which_expense_to_delete-1])
                print("Expense successfuly deleted!")
        except ValueError:
            print('Please enter valid expense')
    else:
        print("You don't have any expenses to delete! Add an expense first!")

def see_categorized_sum(username):
    all_categories = []
    for dic in persons[username].expenses:
        for key, value in dic.items():
            if key == 'Category':
                all_categories.append(value)
    categories_with_more_than_one = []
    categories_with_one = []
    for index, cat in enumerate(all_categories):
        number = all_categories.count(cat)
        if number > 1:
            categories_with_more_than_one.append(persons[username].expenses[index]['Category'])
        if number == 1:
            categories_with_one.append(persons[username].expenses[index]['Category'])
    categories_with_more_than_one = list(set(categories_with_more_than_one))
    the_last_dic = {}
    for categ in categories_with_more_than_one:
        sum_of_categ = 0
        for i, dic in enumerate(persons[username].expenses):
            for key, value in dic.items():
                if value == categ:
                    sum_of_categ += (persons[username].expenses[i]['Price'] * persons[username].expenses[i]["Amount"])
        the_last_dic[categ] = sum_of_categ
    the_last_dic_2 = {}
    for categ in categories_with_one:
        num_of_categ = 0
        for i, dic in enumerate(persons[username].expenses):
            for key, value in dic.items():
                if value == categ:
                    num_of_categ = persons[username].expenses[i]['Price']
        the_last_dic_2[categ] = num_of_categ
    if the_last_dic:   
        print('The categories with more than one expense and the sum of their expenses:')
        print(the_last_dic)
    if the_last_dic_2:
        print('The categories with one expense and the sum of their expenses:')
        print(the_last_dic_2)

def dic_to_list_for_export(dic = persons, initial_list = [['Username', 'expenses']]):
    """
    Created this function to help the export_all_usernames_and_passwords function.
    The csv writer needs the data in this format:
    data = [
        ["turtle", "weapon"],
        ['Leonardo', "katana"],
        ['Donatello', "bo staff"]
    ]
    And this function creates this.

    Put the titles of the columns of the csv you want to have in the initial list
    """
    command = initial_list[0][-1]
    for username, user in persons.items():
        if username != 'admin':
            initial_list.append([username, getattr(user, command)])
    return initial_list

def export_expenses_as_csv_file(username):
    if persons[username].expenses:
        user_input_1 = input('What do you want to name your file?: ')
        try:
            import csv
            with open(user_input_1 + '.csv', 'w', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(dic_to_list_for_export())
        except:
            print('Saving failed!')
        else:
            import os
            print(f"File saved successfuly to {os.getcwd()}.")
    else:
        print("You don't have any expenses yet!")

##############################################
#### Functions and loops concerning admin ####
##############################################


def see_all_users(persons = persons):
    print('These are all the valid usernames:')
    usernames = [i for i in persons.keys()]
    print(usernames)
    return usernames

def add_regular_user(persons = persons):
    admin_add_user_username = input('Add new username: ')
    if admin_add_user_username in persons.keys():
        print('Username already exists!')
    else:
        admin_add_user_password = input(f'Add password for username "{admin_add_user_username}": ')
        if len(admin_add_user_password) < 5:
            print("Password length too short! Min length = 5")
            add_regular_user()
        else:
            persons[admin_add_user_username] = User(username= admin_add_user_username, password= admin_add_user_password)

def remove_regular_user(persons = persons):
    all_of_the_users = see_all_users()
    for i, user in enumerate(all_of_the_users, start = 1):
        print(f"User No. {i}: {user}")
    try:
        admin_input_remove = int(input(f'Which user do you want to remove? (enter number between 1 and {i}): '))
        true_index = admin_input_remove - 1
        the_username_to_be_removed = all_of_the_users[true_index]
        persons.pop(the_username_to_be_removed)
    except:
        print('Please enter valid user number.')
        remove_regular_user()
    else:
        print(f'User with the username "{the_username_to_be_removed}" removed.')

def change_username_password(persons = persons):
    print(f"These are all the people in the security database:")
    for username, user in persons.items():
        print(f"Username: {username}, Password: {user.password()}")
    all_of_the_users = see_all_users()
    admin_input_change = input("Enter username you want to change pascode for: ")
    if admin_input_change not in all_of_the_users:
        print('Please enter valid username')
        change_username_password()
    else:
        print(f'The pascode for username "{admin_input_change}" is now: {persons[admin_input_change].password()}')
        admin_new_password = input('Enter new password: ')
        if len(admin_new_password) < 5:
            print("Password length too short! Min length = 5")
            change_username_password()
        else:
            admin_new_password_2 = input('Re-enter password: ')
            if admin_new_password == admin_new_password_2:
                persons[admin_input_change].password = admin_new_password_2
                print('Password successfuly changed!')
            else:
                print("'The passwords don't match!'")
                change_username_password()

def dic_to_list_for_export(dic = persons, initial_list = ['Username', 'Password']):
    """
    Created this function to help the export_all_usernames_and_passwords function.
    The csv writer needs the data in this format:
    data = [
        ["turtle", "weapon"],
        ['Leonardo', "katana"],
        ['Donatello', "bo staff"]
    ]
    And this function creates this.

    Put the titles of the columns of the csv you want to have in the initial list
    """
    for username, user in persons.items():
        initial_list.append([username, user.password])
    return initial_list

def export_all_usernames_and_passwords(persons = persons):
    admin_input_export = input("Enter file name to be saved: ")
    try:
        import csv
        with open(f'{admin_input_export}.csv', 'w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(dic_to_list_for_export(persons = persons, initial_list= ['Username', 'password']))
    except:
        print('export failed!')
    else:
        import os
        print(f'file saved to {os.getcwd()}')

#################################################
#### Functions and loops concerning security ####
#################################################

def create_number_of_false_tries(persons = persons):
    """
    to create a initial dictionary and give all the usernames a 0 number. 0 is the number of tries failed
    for login.
    We create this to keep track of the number of attemps people do to log in.
    """
    number_of_false_tries_initial_dic = {}
    usernames = [i for i in persons.keys()]
    
    for username in usernames:
        number_of_false_tries_initial_dic[username] = 0
    
    return number_of_false_tries_initial_dic

list_of_banned_usernames = []

remaining_attempts = 3
def forget_user_pass_page():
    login_page_header.pack_forget()
    login_page_content.pack_forget()
def reset_remaining_try():
    global remaining_attempts
    remaining_attempts = 3
    remaining_attempt_label.config(text=f'Remaining attempts: {remaining_attempts}')
def login(event = None):
    username = username_entry.get()
    password = password_entry.get()
    if username and password:
        all_passwords = [i for i in persons.values().password]
        if username in persons.keys():
            print(username, password) 
def bring_back_everything():
    pass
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
    pass
def exit(event = None):
    root.destroy()


# (((((((((((((((((((((((( ))))))))))))))))))))))))
#  ((((((((((((((((((  Front End ))))))))))))))))))
# (((((((((((((((((((((((( ))))))))))))))))))))))))

# structure:
# -- Login page
# ------ login page franes
# ------ login page functions
# ------ header frame widgets
# ------ content frame widgets
# ------ footer frame widgets

# -- Persons page
# ------ person frame widgets
# ------ header frame widgets
# ------ sidebar frame widgets
# ------ overview frame widgets
# ------ add_expense frame widgets
# ------ footer frame widgets

# -- Admins page
# ------ header frame widgets
# ------ sidebar frame widgets
# ------ overview frame widgets
# ------ add_user frame widgets
# ------ footer frame widgets

root = tk.Tk()
root.geometry('600x400')


# ////////////////////
# //// Login Page ////
# ////////////////////

#######################
## Login page Frames ##
#######################

login_page_header = tk.Frame(root, bg='gray')
login_page_header.place(relx=150/600, rely=0, anchor='nw', relwidth=300/600, relheight=100/400)
login_page_header.pack_propagate(False)
login_page_content = tk.Frame(root, bg='darkgray')
login_page_content.place(relx=150/600, rely=100/400, anchor='nw', relheight=270/400, relwidth=300/600)
login_page_content.pack_propagate(False)
login_page_footer = tk.Frame(root, bg='steelblue')
login_page_footer.place(relx=150/600, rely=370/400, anchor='nw', relwidth=300/600, relheight=30/400)
login_page_footer.pack_propagate(False)
login_page_header.lift()

################################
##### login page functions #####
################################




################################
##### header frame widgets #####
################################

label1 = tk.Label(login_page_header, text='Expense Tracker',
                  font=('Arial', 20, 'bold'), background='gray')
label1.place(anchor='n', relx=0.5, rely=0, relheight=0.75, relwidth=1)
label = tk.Label(login_page_header, text='Welcome!',
                  font=15, background='gray')
label.place(relx=0.5, rely=0.5, anchor='n', relheight=0.5, relwidth=0.75)


#################################
##### content frame widgets #####
#################################

label = tk.Label(login_page_content, text='🧑 Username', font=('Arial', 13, 'bold'), bg='darkgray')
label.place(relx=16/300, rely=8/270, anchor='nw', relheight=30/270, relwidth=100/300)
username_entry = ttk.Entry(login_page_content, font=4)
username_entry.place(relx=16/300, rely=42/270, anchor='nw', relheight=25/270, relwidth=200/300)
label = tk.Label(login_page_content, text='🔑 Password', font=('Arial', 13, 'bold'), bg='darkgray')
label.place(relx=16/300, rely=(8+30+4+25+6)/270, anchor='nw', relheight=30/270, relwidth=100/300)
password_entry = ttk.Entry(login_page_content, show='*', font=4)
password_entry.place(relx=16/300, rely=(8+30+4+25+6+30+4)/270, anchor='nw', relheight=25/270, relwidth=200/300)
password_show_b = ttk.Button(login_page_content,
                             text='👁',
                             command=start_show_password)
password_show_b.place(relx=(16+200+10)/300, rely=(8+30+4+25+6+30+4)/270, anchor='nw', relheight=25/270, relwidth=30/300)
login_b= ttk.Button(login_page_content, text='Login',
                    command=login)
login_b.place(relx=16/300, rely=(8+30+4+25+6+30+4+25+16)/270, anchor='nw', relheight=25/270, relwidth=(300-16-16-10)/600)
clear_b = ttk.Button(login_page_content, text='Clear',
                     command=clear)
clear_b.place(relx=(16+129+10)/300, rely=(8+30+4+25+6+30+4+25+16)/270, anchor='nw', relheight=25/270, relwidth=(300-16-16-10)/600)
error_label = ttk.Label(login_page_content, text=' ',
                        foreground='red', anchor='center', background='darkgray')
error_label.place(relx=16/300, rely=(8+30+4+25+6+30+4+25+16+25+16)/270, anchor='nw', relheight=30/270, relwidth=268/300)
remaining_attempt_label = ttk.Label(login_page_content, text=f'Remaining attempts: {remaining_attempts}', background='darkgray',
                                    font=('Arial', 12, 'bold'), anchor='center')
remaining_attempt_label.place(relx=150/300, rely=(8+30+4+25+6+30+4+25+16+25+16+30+9)/270, anchor='n', relheight=30/270, relwidth=268/300)

################################
##### footer frame widgets #####
################################

label = ttk.Label(login_page_footer, text='Expense Tracker V4.0', background='steelblue', anchor='center')
label.place(relx=0.25, rely=5/30, anchor='nw', relheight=2/3, relwidth=0.5)

# //////////////////////
# //// Persons Page ////
# //////////////////////


# ########################
# ## person page Frames ##
# ########################

# person_page_header = tk.Frame(root, bg='steelblue', height=40)
# person_page_header.place(relx=0, rely=0, anchor='nw', relwidth=1, relheight=40/400)
# person_page_footer = tk.Frame(root, height=25, bg='steelblue')
# person_page_footer.place(relx=0, rely=(40+140+200)/400, anchor='nw', relwidth=1, relheight=30/400)
# person_page_sidebar = tk.Frame(root, bg='lightgray', width= 150)
# person_page_sidebar.place(relx=0, rely=40/400, anchor='nw', relwidth=150/600, relheight=340/400)
# person_page_sidebar.pack_propagate(False)
# person_page_overview = tk.Frame(root, bg='darkgray', height=140)
# person_page_overview.place(relx=150/600, rely=40/400, anchor='nw', relwidth=450/600, relheight=140/400)
# person_page_add_expense_frame = tk.Frame(root, bg='skyblue', height=205)
# person_page_add_expense_frame.place(relx=150/600, rely=180/400, anchor='nw', relwidth=450/600, relheight=200/400)


# ################################
# ##### header frame widgets #####
# ################################


# label = tk.Label(person_page_header, bg='steelblue', font=('Arial', 20, 'bold'), text='Expense Tracker 💰')
# label.place(relx=10/600, rely=5/40, anchor='nw', relheight=30/40, relwidth=250/600)
# label = tk.Label(person_page_header, bg='steelblue', font=15, text='User 👤')
# label.place(relx=585/600, rely=5/40, anchor='ne', relheight=30/40, relwidth=80/600)


# ###########################
# ## sidebar frame widgets ##
# ###########################


# reports_b = tk.Button(person_page_sidebar, text='Reports 📊', font=18)
# reports_b.place(relx=10/150, rely=20/340, anchor='nw', relheight=56/340, relwidth=130/150)
# see_previous_b = tk.Button(person_page_sidebar, text='Previous Expenses', font=('Arial',9))
# see_previous_b.place(relx=10/150, rely=(20+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)
# set_max_budget_b = tk.Button(person_page_sidebar, text='Set max budget', font=5)
# set_max_budget_b.place(relx=10/150, rely=(20+56+5+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)
# export_expenses_b = tk.Button(person_page_sidebar, text='Export 🧾', font=15)
# export_expenses_b.place(relx=10/150, rely=(20+56+5+56+5+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)
# logout_b = tk.Button(person_page_sidebar, text='Logout', font=15)
# logout_b.place(relx=10/150, rely=(20+56+5+56+5+56+5+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)


# ############################
# ## overview frame widgets ##
# ############################


# label = tk.Label(person_page_overview, text='📋 Overview', font=('Arial', 17,'bold'), bg='darkgray', anchor='w')
# label.place(relx=5/450, rely=5/140, anchor='nw', relheight=30/140, relwidth=((430/3)+(430/6))/450)
# total_label = tk.Label(person_page_overview, bg='white', font=19, text=f'Total\n\n€0')
# total_label.place(relx=5/450, rely=(5+30+5)/140, anchor='nw', relheight=95/140, relwidth=(430/3)/450)
# count_label = tk.Label(person_page_overview, bg='white', font=19, text=f'Count\n\n0')
# count_label.place(relx=(5+(430/3)+5)/450, rely=(5+30+5)/140, anchor='nw', relheight=95/140, relwidth=(430/3)/450)
# average_label = tk.Label(person_page_overview, bg='white', font=19, text=f'Average\n\n€0')
# average_label.place(relx=(5+(430/3)+5+(430/3)+5)/450, rely=(5+30+5)/140, anchor='nw', relheight=95/140, relwidth=(430/3)/450)


# ###############################
# ## add_expense frame widgets ##
# ###############################



# label = tk.Label(person_page_add_expense_frame, text='💸 Add Expense', font=('Arial', 17,'bold'), bg='skyblue', anchor='w')
# label.place(relx=5/430, rely=5/200, anchor='nw', relheight=30/200, relwidth=1)
# label = tk.Label(person_page_add_expense_frame, text='Category', font=('Arial', 13), bg='skyblue')
# label.place(relx=5/430, rely=(5+30+5)/200, anchor='nw', relheight=25/200, relwidth=70/450)
# label = tk.Label(person_page_add_expense_frame, text='Price', font=('Arial', 13), bg='skyblue')
# label.place(relx=5/430, rely=(5+30+5+25+5)/200, anchor='nw', relheight=25/200, relwidth=70/450)
# label = tk.Label(person_page_add_expense_frame, text='Amount', font=('Arial', 13), bg='skyblue')
# label.place(relx=5/430, rely=(5+30+5+25+5+25+5)/200, anchor='nw', relheight=25/200, relwidth=70/450)

# name_entry = tk.Entry(person_page_add_expense_frame)
# name_entry.place(relx=(5+70+10)/430, rely=(5+30+5)/200, anchor='nw', relheight=25/200, relwidth=170/450)
# amount_entry = tk.Entry(person_page_add_expense_frame)
# amount_entry.place(relx=(5+70+10)/430, rely=(5+30+5+25+5)/200, anchor='nw', relheight=25/200, relwidth=170/450)
# cat_entry = tk.Entry(person_page_add_expense_frame)
# cat_entry.place(relx=(5+70+10)/430, rely=(5+30+5+25+5+25+5)/200, anchor='nw', relheight=25/200, relwidth=170/450)
# add_expense_button = tk.Button(person_page_add_expense_frame, text='Add Expense', font=('Arial', 13))
# add_expense_button.place(relx=45/430, rely=(5+30+5+25+5+25+5+25+25)/200, anchor='nw', relheight=30/200, relwidth=160/450)
# clear_button = tk.Button(person_page_add_expense_frame, text='Clear', font=('Arial', 13))
# clear_button.place(relx=(45+160+40)/430, rely=(5+30+5+25+5+25+5+25+25)/200, anchor='nw', relheight=30/200, relwidth=160/450)

# notif_label = tk.Label(person_page_add_expense_frame, text='Notif goes here', font=('Arial', 7,'bold'), bg='red', anchor='center')
# notif_label.place(relx=1, rely=(5+30+5+5)/200, anchor='ne', relheight=(25+5+25+5+25-10)/200, relwidth=165/450)

# ##########################
# ## Footer frame widgets ##
# ##########################

# label = tk.Label(person_page_footer, bg='steelblue', font=('Arial', 10,'bold'), text='Version 4.1', anchor='n')
# label.place(relx=150/600, rely=1/30, anchor='nw', relheight=20/30, relwidth=300/600)


#############
## Report ##
#############

# behind_frame = tk.Frame(root, bg='beige')
# behind_frame.place(relx=150/600, rely=40/400, relheight=340/400, relwidth=450/600)
# behind_frame1 = tk.Frame(root, bg='beige', highlightbackground='black', highlightthickness=2)
# behind_frame1.place(relx=155/600, rely=45/400, relheight=330/400, relwidth=440/600)


# ////////////////////
# //// Admin Page ////
# ////////////////////

################################
##### header frame widgets #####
################################


# label = tk.Label(person_page_header, bg='steelblue', font=('Arial', 20, 'bold'), text='Expense Tracker 💰')
# label.place(relx=10/600, rely=5/40, anchor='nw', relheight=30/40, relwidth=250/600)
# label = tk.Label(person_page_header, bg='steelblue', font=15, text='Admin 🛡️')
# label.place(relx=585/600, rely=5/40, anchor='ne', relheight=30/40, relwidth=90/600)


# ###########################
# ## sidebar frame widgets ##
# ###########################


# reports_b = tk.Button(person_page_sidebar, text='Reports 📊', font=18)
# reports_b.place(relx=10/150, rely=20/340, anchor='nw', relheight=56/340, relwidth=130/150)
# see_previous_b = tk.Button(person_page_sidebar, text='Remove Users', font=('Arial',9))
# see_previous_b.place(relx=10/150, rely=(20+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)
# set_max_budget_b = tk.Button(person_page_sidebar, text='Change Info', font=5)
# set_max_budget_b.place(relx=10/150, rely=(20+56+5+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)
# export_expenses_b = tk.Button(person_page_sidebar, text='Export 🧾', font=15)
# export_expenses_b.place(relx=10/150, rely=(20+56+5+56+5+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)
# logout_b = tk.Button(person_page_sidebar, text='Logout', font=15)
# logout_b.place(relx=10/150, rely=(20+56+5+56+5+56+5+56+5)/340, anchor='nw', relheight=56/340, relwidth=130/150)


# ############################
# ## overview frame widgets ##
# ############################


# label = tk.Label(person_page_overview, text='📋 Overview', font=('Arial', 17,'bold'), bg='darkgray', anchor='w')
# label.place(relx=5/450, rely=5/140, anchor='nw', relheight=30/140, relwidth=((430/3)+(430/6))/450)
# total_label = tk.Label(person_page_overview, bg='white', font=19, text=f'Regular Users\n\n0')
# total_label.place(relx=5/450, rely=(5+30+5)/140, anchor='nw', relheight=95/140, relwidth=(430/3)/450)
# count_label = tk.Label(person_page_overview, bg='white', font=19, text=f'Stored Records\n\n0')
# count_label.place(relx=(5+(430/3)+5)/450, rely=(5+30+5)/140, anchor='nw', relheight=95/140, relwidth=(430/3)/450)
# average_label = tk.Label(person_page_overview, bg='white', font=19, text=f'Admins\n\n1')
# average_label.place(relx=(5+(430/3)+5+(430/3)+5)/450, rely=(5+30+5)/140, anchor='nw', relheight=95/140, relwidth=(430/3)/450)


# ############################
# ## add_user frame widgets ##
# ############################



# add_regular_user_label = tk.Label(person_page_add_expense_frame, text='💸 Add Regular User', font=('Arial', 17,'bold'), bg='skyblue', anchor='w')
# add_regular_user_label.place(relx=5/430, rely=5/200, anchor='nw', relheight=30/200, relwidth=1)
# new_username_label = tk.Label(person_page_add_expense_frame, text='Username', font=('Arial', 13), bg='skyblue')
# new_username_label.place(relx=5/430, rely=(5+30+5+25)/200, anchor='nw', relheight=25/200, relwidth=75/450)
# new_password_label = tk.Label(person_page_add_expense_frame, text='Password', font=('Arial', 13), bg='skyblue')
# new_password_label.place(relx=5/430, rely=(5+30+5+25+25+10)/200, anchor='nw', relheight=25/200, relwidth=70/450)


# new_username_entry = tk.Entry(person_page_add_expense_frame)
# new_username_entry.place(relx=(5+70+10)/430, rely=(5+30+5+25)/200, anchor='nw', relheight=25/200, relwidth=170/450)
# new_password_entry = tk.Entry(person_page_add_expense_frame)
# new_password_entry.place(relx=(5+70+10)/430, rely=(5+30+5+25+25+10)/200, anchor='nw', relheight=25/200, relwidth=170/450)


# add_user_button = tk.Button(person_page_add_expense_frame, text='Add User', font=('Arial', 13))
# add_user_button.place(relx=45/430, rely=(5+30+5+25+5+25+5+25+25)/200, anchor='nw', relheight=30/200, relwidth=160/450)
# clear_button = tk.Button(person_page_add_expense_frame, text='Clear', font=('Arial', 13))
# clear_button.place(relx=(45+160+40)/430, rely=(5+30+5+25+5+25+5+25+25)/200, anchor='nw', relheight=30/200, relwidth=160/450)

# notif_label = tk.Label(person_page_add_expense_frame, text='Notif goes here', font=('Arial', 7,'bold'), bg='red', anchor='center')
# notif_label.place(relx=1, rely=(5+30+5+5)/200, anchor='ne', relheight=(25+5+25+5+25-10)/200, relwidth=165/450)

# ##########################
# ## Footer frame widgets ##
# ##########################

# label = tk.Label(person_page_footer, bg='steelblue', font=('Arial', 10,'bold'), text='Version 4.1', anchor='n')
# label.place(relx=150/600, rely=1/30, anchor='nw', relheight=20/30, relwidth=300/600)


###########
## Binds ##
###########

root.bind('<Escape>', exit)
login_page_content.bind('<Return>', login)


root.mainloop()