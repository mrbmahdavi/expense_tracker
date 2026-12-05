print("********")
print("Welcome to the ULTIMATE expense tracker")
print("You are using expense tracker V 3.3")
print("********")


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

valid_inputs = ['1', '2', '3','4', '5', '6', '7', '8']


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



def main_user_loop(username):
    print("What do you want to do?\n 1. Add a new Expense\n 2. See previous expenses\n 3. See the stats\n 4. exit\n 5. Set a max budget\n 6. Delete an expense\n 7. See categorized sum\n 8. Export expenses to a csv file")
    user_input = input("What's on your mind? (1/2/3/4/5/6/7/8): ")
    
    if user_input not in valid_inputs:
        print('Enter valid input!')
    
    elif user_input == '4':
        global a
        a = False
        return a
    elif user_input == '1':
        add_new_expense(username= username)
    elif user_input == '2':
        show_previous_expences(username= username)
    elif user_input == '3':
        see_the_stats(username= username)
    elif user_input == '5':
        set_a_max_budget(username= username)
    elif user_input == '6':
        delete_an_expense(username= username)
    elif user_input == '7':
        see_categorized_sum(username= username)
    elif user_input == '8':
        export_expenses_as_csv_file(username= username)

##############################################
#### Functions and loops concerning admin ####
##############################################


admin_valid_inputs = ['1','2','3','4','5','6','7']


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


def main_admin_loop():
    print("A list of the commands:\n 1. Add regular users\n 2. Remove regular users\n 4. exit\n 5. See all users\n 6. Change users username/password\n 7. export all usernames and passwords as text file")
    admin_input = input('What do you want to do?: ')
    if admin_input == '4':
        global a
        a = False
        return a 
    if admin_input not in admin_valid_inputs:
        print('Please enter valid input')
    elif admin_input == '5':
        see_all_users()
    elif admin_input == '1':
        add_regular_user()
    elif admin_input == '2':
        remove_regular_user()
    elif admin_input == '6':
        change_username_password()
    elif admin_input == '7':
        export_all_usernames_and_passwords()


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

#######################
#### The main loop ####
#######################

while True:
    user_input_security_username = input('Enter username: ')
    if user_input_security_username == 'exit':
        break
    elif user_input_security_username.lower() not in persons.keys():
        print('please enter valid username.')
    else:
        a = True
        number_of_false_tries = create_number_of_false_tries(persons)
        while number_of_false_tries[user_input_security_username] < 4 and a == True and user_input_security_username not in list_of_banned_usernames:
            user_input_security_password = input('Enter password: ')
            if user_input_security_password == persons[user_input_security_username].password:
                print('You are logged in successfuly!')
                print(f"Welcome {user_input_security_username}!")
                if user_input_security_username.lower() == 'admin':
                    while a == True:
                        main_admin_loop()
                else:
                    while a == True:
                        main_user_loop(username= user_input_security_username)
            else:
                print('wrong password!')
                number_of_false_tries[user_input_security_username] += 1
                print(f"No of failed attempts for username {user_input_security_username}: {number_of_false_tries[user_input_security_username]}")
        if user_input_security_username in list_of_banned_usernames:
            print('You are banned!')
        elif number_of_false_tries[user_input_security_username] >= 4:
            print("You tried too many times! Please try in 10 minutes") # add time here! the username added to this list should be deleted after 10 minutes
            if user_input_security_username not in list_of_banned_usernames:
                list_of_banned_usernames.append(user_input_security_username)
        
