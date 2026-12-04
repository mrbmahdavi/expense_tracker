print("********")
print("Welcome to the ULTIMATE expense tracker")
print("You are using expense tracker V 3.2")
print("********")

#################################################
#### Functions and loops concerning the user ####
#################################################

expenses = []
valid_inputs = ['1', '2', '3','4', '5', '6', '7', '8']


def calculate_sum_and_num_of_expenses(expenses = expenses):
    sum_of_expenses = 0
    for dic in expenses:
        sum_of_expenses += dic['Price'] * dic['Amount']
    num_of_expenses = len(expenses)
    return sum_of_expenses, num_of_expenses

def my_argmax(a_list_of_numbers):
    max_0 = 0
    argmax_0 = None
    for index, number in enumerate(a_list_of_numbers):
        if max_0 < number:
            max_0 = number
            argmax_0 = index
    return argmax_0

def add_new_expense():
    """
    Adds new expense to the list of expenses.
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
        new_expense['Category'] = new_category
        new_expense['Price'] = new_price
        new_expense['Amount'] = new_amount
        expenses.append(new_expense)
        print('New Expence added!')

def show_previous_expences(expenses = expenses):
    if expenses:
        print("Previous Expences:")
        print()
        for i, ex in enumerate(expenses, start = 1):
            print(f"Expense No. {i}: Is in category {ex['Category']}. You baught {ex['Amount']} for {ex['Price']}.\n")
    else:
        print("You don't have any expenses yet!")

def see_the_stats(expenses = expenses):
    if expenses:
        sum_of_expenses_without_amount = 0
        max_expense = 0
        min_expense = 10**80 

        sum_of_expenses, num_of_expenses = calculate_sum_and_num_of_expenses(expenses)
        
        for dic in expenses:
            sum_of_expenses_without_amount += dic['Price']
            for key, value in dic.items():
                if key == "Price" and value >= max_expense:
                    max_expense = value 
                if key == "Price" and value < min_expense:
                    min_expense = value
        prices = []
        for dic in expenses:
            prices.append(dic['Price'])

                            
        print(f"1. The sum of expenses are: {round(sum_of_expenses, 3)}.")
        print(f"2. The number of the expenses are: {num_of_expenses}.")
        print(f"3. The average of expenses are: {sum_of_expenses_without_amount / num_of_expenses}.")
        print(f"4. The most expensive item is {expenses[my_argmax(prices)]}.")
        print(f"5. The Cheapest item is {min_expense}.")
    else:
        print("You don't have any expenses yet!")

def set_a_max_budget(expenses = expenses):
    try:
        new_budget = float(input("What is your current budget?: "))
        sum_of_expenses, _ = calculate_sum_and_num_of_expenses(expenses)

        if sum_of_expenses == new_budget:
            print("Your ends meet tight! Your spending exactly as much as you want!")
        elif sum_of_expenses > new_budget:
            print("Your ends doesn't meet! you are spending money more than you should!")
            print(f"Your spending this much more: {round(sum_of_expenses - new_budget, 3)}")
        elif sum_of_expenses < new_budget:
            print(f"You have room to breath! You can spend {round(new_budget - sum_of_expenses, 3)} more.")
    except ValueError:
        print("Enter valid budget number!")

def delete_an_expense(expenses = expenses):
    if expenses:
        all_categories = []
        for dic in expenses:
            all_categories.append(dic['Category'])    
        print("These are your expenses:")
        for i,dic in enumerate(expenses, start = 1):
            print(f"Expense {i}: Is in category {dic['Category']}. You baught {dic['Amount']} for {dic['Price']}.\n")

        try: 
            which_expense_to_delete = int(input(f"Which expense should I delete?:(enter integer between [1 and {len(expenses)}]): "))
            if which_expense_to_delete not in [i+1 for i in range(len(expenses))]:
                raise ValueError("Enter valid expense number")
            else:
                expenses.remove(expenses[which_expense_to_delete-1])
                print("Expense successfuly deleted!")
        except ValueError:
            print('Please enter valid expense')
    else:
        print("You don't have any expenses to delete! Add an expense first!")

def see_categorized_sum(expenses = expenses):
    all_categories = []
    for dic in expenses:
        for key, value in dic.items():
            if key == 'Category':
                all_categories.append(value)
    categories_with_more_than_one = []
    categories_with_one = []
    for index, cat in enumerate(all_categories):
        number = all_categories.count(cat)
        if number > 1:
            categories_with_more_than_one.append(expenses[index]['Category'])
        if number == 1:
            categories_with_one.append(expenses[index]['Category'])
    categories_with_more_than_one = list(set(categories_with_more_than_one))
    the_last_dic = {}
    for categ in categories_with_more_than_one:
        sum_of_categ = 0
        for i, dic in enumerate(expenses):
            for key, value in dic.items():
                if value == categ:
                    sum_of_categ += (expenses[i]['Price'] * expenses[i]["Amount"])
        the_last_dic[categ] = sum_of_categ
    the_last_dic_2 = {}
    for categ in categories_with_one:
        num_of_categ = 0
        for i, dic in enumerate(expenses):
            for key, value in dic.items():
                if value == categ:
                    num_of_categ = expenses[i]['Price']
        the_last_dic_2[categ] = num_of_categ
    if the_last_dic:   
        print('The categories with more than one expense and the sum of their expenses:')
        print(the_last_dic)
    if the_last_dic_2:
        print('The categories with one expense and the sum of their expenses:')
        print(the_last_dic_2)


def export_expenses_as_txt_file(expenses = expenses):
    if expenses:
        user_input_1 = input('What do you want to name your file?: ')
        try:
            with open(user_input_1, 'w', encoding='utf-8') as file:
                print(expenses, file= file)
        except:
            print('Saving failed!')
        else:
            import os
            print(f"File saved successfuly to {os.getcwd()}.")
    else:
        print("You don't have any expenses yet!")



def main_user_loop(expenses = expenses):
    print("What do you want to do?\n 1. Add a new Expense\n 2. See previous expenses\n 3. See the stats\n 4. exit\n 5. Set a max budget\n 6. Delete an expense\n 7. See categorized sum\n 8. Export expenses to a text file")
    user_input = input("What's on your mind? (1/2/3/4/5/6/7/8): ")
    
    if user_input not in valid_inputs:
        print('Enter valid input!')
    
    elif user_input == '4':
        global a
        a = False
        return a
    elif user_input == '1':
        add_new_expense()
    elif user_input == '2':
        show_previous_expences()
    elif user_input == '3':
        see_the_stats()
    elif user_input == '5':
        set_a_max_budget()
    elif user_input == '6':
        delete_an_expense()
    elif user_input == '7':
        see_categorized_sum()
    elif user_input == '8':
        export_expenses_as_txt_file()

##############################################
#### Functions and loops concerning admin ####
##############################################


admin_valid_inputs = ['1','2','3','4','5','6','7']
all_people = {
    "user_1": "123456",
    "user_2": 'qwerty',
    "admin": 'admin'
}

def see_all_users(all_people = all_people):
    print('These are all the valid usernames:')
    usernames = [i for i in all_people.keys()]
    print(usernames)
    return usernames

def add_regular_user():
    admin_add_user_username = input('Add new username: ')
    if admin_add_user_username in all_people.keys():
        print('Username already exists!')
    else:
        admin_add_user_password = input(f'Add password for username "{admin_add_user_username}": ')
        if len(admin_add_user_password) < 5:
            print("Password length too short! Min length = 5")
            add_regular_user()
        else:
            all_people[admin_add_user_username] = admin_add_user_password

def remove_regular_user(all_people = all_people):
    all_of_the_users = see_all_users(all_people= all_people)
    for i, user in enumerate(all_of_the_users, start = 1):
        print(f"User No. {i}: {user}")
    try:
        admin_input_remove = int(input(f'Which user do you want to remove? (enter number between 1 and {i}): '))
        true_index = admin_input_remove - 1
        the_username_to_be_removed = all_of_the_users[true_index]
        all_people.pop(the_username_to_be_removed)
    except:
        print('Please enter valid user number.')
        remove_regular_user()
    else:
        print(f'User with the username "{the_username_to_be_removed}" removed.')

def change_username_password(all_people = all_people):
    print(f"These are all the people in the security database:")
    for username, password in all_people.items():
        print(f"Username: {username}, Password: {password}")
    all_of_the_users = see_all_users(all_people)
    admin_input_change = input("Enter username you want to change pascode for: ")
    if admin_input_change not in all_of_the_users:
        print('Please enter valid username')
        change_username_password()
    else:
        print(f'The pascode for username "{admin_input_change}" is now: {all_people[admin_input_change]}')
        admin_new_password = input('Enter new password: ')
        if len(admin_new_password) < 5:
            print("Password length too short! Min length = 5")
            change_username_password()
        else:
            admin_new_password_2 = input('Re-enter password: ')
            if admin_new_password == admin_new_password_2:
                all_people[admin_input_change] = admin_new_password_2
                print('Password successfuly changed!')
            else:
                print("'The passwords don't match!'")
                change_username_password()

def dic_to_list_for_export(dic = all_people):
    """
    Created this function to help the export_all_usernames_and_passwords function.
    The csv writer needs the data in this format:
    data = [
        ["turtle", "weapon"],
        ['Leonardo', "sword"]
    ]
    And this function creates this.
    """
    initial_list = [['Username', 'Password']]
    for key, value in dic.items():
        initial_list.append([key, value])
    return initial_list

def export_all_usernames_and_passwords(all_people = all_people):
    admin_input_export = input("Enter file name to be saved: ")
    try:
        import csv
        with open(f'{admin_input_export}.csv', 'w', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(dic_to_list_for_export(all_people))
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

def create_number_of_false_tries(all_people):
    """
    to create a initial dictionary and give all the usernames a 0 number. 0 is the number of tries failed
    for login.
    We create this to keep track of the number of attemps people do to log in.
    """
    number_of_false_tries_initial_dic = {}
    usernames = [i for i in all_people.keys()]
    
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
    elif user_input_security_username.lower() not in all_people.keys():
        print('please enter valid username.')
    else:
        a = True
        number_of_false_tries = create_number_of_false_tries(all_people)
        while number_of_false_tries[user_input_security_username] < 4 and a == True and user_input_security_username not in list_of_banned_usernames:
            user_input_security_password = input('Enter password: ')
            if user_input_security_password == all_people[user_input_security_username]:
                print('You are logged in successfuly!')
                print(f"Welcome {user_input_security_username}!")
                if user_input_security_username.lower() == 'admin':
                    while a == True:
                        main_admin_loop()
                else:
                    while a == True:
                        main_user_loop(expenses= expenses)
            else:
                print('wrong password!')
                number_of_false_tries[user_input_security_username] += 1
                print(f"No of failed attempts for username {user_input_security_username}: {number_of_false_tries[user_input_security_username]}")
        if user_input_security_username in list_of_banned_usernames:
            print('You are banned!')
        elif number_of_false_tries[user_input_security_username] >= 4:
            print("You tried too many times! Please try in 10 minutes") # add time here! the username added to this list should be deleted after 10 minutes
            list_of_banned_usernames.append(user_input_security_username)
        
