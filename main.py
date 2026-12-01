print("********")
print("Welcome to the ULTIMATE expense tracker")
print("You are using expense tracker V 1.3")
print("********")
expenses = []
valid_inputs = ['1', '2', '3','4', '5', '6', '7']


def add_new_expense():
    new_expense = {}
    try:
        new_category = input("Where did you spend the money?: ")
        if not new_category.replace(" ", "").isalpha():
            raise ValueError
        new_price = float(input("How much did you spend?: "))
        if new_price < 0:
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

def show_previous_expences():
    if expenses:
        print("Previous Expences:")
        print()
        for i, ex in enumerate(expenses, start = 1):
            print(f"Expense No. {i}: Is in category {ex['Category']}. You baught {ex['Amount']} for {ex['Price']}.\n")
    else:
        print("You don't have any expenses yet!")

def see_the_stats():
    sum_of_expenses = 0
    sum_of_expenses_without_amount = 0
    num_of_expenses = 0
    max_expense = 0
    min_expense = 10**80 
    
    for dic in expenses:
        sum_of_expenses += dic['Price'] * dic['Amount']
        sum_of_expenses_without_amount += dic['Price']
        num_of_expenses += 1
        for key, value in dic.items():
            if key == "Price" and value >= max_expense:
                max_expense = value 
            if key == "Price" and value < min_expense:
                min_expense = value
                        
    print(f"1. The sum of expenses are: {round(sum_of_expenses, 3)}.")
    print(f"2. The number of the expenses are: {num_of_expenses}.")
    print(f"3. The average of expenses are: {sum_of_expenses_without_amount / num_of_expenses}.")
    print(f"4. The max expense is {max_expense}.")
    print(f"5. The min expense is {min_expense}.")

def set_a_max_budget():
    try:
        new_budget = float(input("What is your current budget?: "))
        sum_of_expenses = 0
        for dic in expenses:
            sum_of_expenses += dic['Price'] * dic['Amount']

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
    all_categories = []
    for dic in expenses:
        all_categories.append(dic['Category'])    
    print("These are your expenses:")
    for i,dic in enumerate(expenses, start = 1):
        print(f"Expense {i}: Is in category {dic['Category']}. You baught {dic['Amount']} for {dic['Price']}.\n")

    try: 
            which_epxense_to_delete = input("Which of these expenses do you want to delete? (Please enter the specific category name): ")
            if which_epxense_to_delete not in all_categories:
                raise ValueError("This is not in the expenses! Enter valid expence category! double check spelling!")
            elif not which_epxense_to_delete.replace(" ", "").isalpha():
                raise ValueError("This is not an expense!")
            else:
                for dic_index, dic in enumerate(expenses):
                    for key, value in dic.items():
                        if value == which_epxense_to_delete:
                            expenses.remove(expenses[dic_index])
    except ValueError:
        print('Please enter valid expense')
    else:
        print("Expense successfuly deleted!")


# *****************************
# ******* The Main Loop *******
# *****************************
while True:
    print("What do you want to do?\n 1. Add a new Expense\n 2. See previous expenses\n 3. See the stats\n 4. exit\n 5. Set a max budget\n 6. Delete an expense\n 7. See categorized sum")
    user_input = input("What's on your mind? (1/2/3/4/5/6): ")
    
    if user_input not in valid_inputs:
        print('Enter valid input!')
    
    elif user_input == '4':
        break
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


