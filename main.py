print("********")
print("Welcome to the ULTIMATE expense tracker")
print("You are using expense tracker V 2.2")
print("********")
expenses = []
valid_inputs = ['1', '2', '3','4', '5', '6', '7', '8']

def calculate_sum_and_num_of_expenses(expenses):
    sum_of_expenses = 0
    for dic in expenses:
        sum_of_expenses += dic['price'] * dic['amount']
    num_of_expenses = len(expenses)
    return sum_of_expenses, num_of_expenses

def argmax(a_list_of_numbers):
    max = 0
    argmax = None
    for index, number in enumerate(a_list_of_numbers):
        if max < number:
            max = number
            argmax = index
    return argmax

def add_new_expense():
    new_expense = {}
    try:
        new_category = input("Where did you spend the money?: ")
        if not new_category.replace(" ", "").isalpha():
            raise ValueError
        new_price = float(input("How much did you spend?(per item): "))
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
        print(f"4. The max expense is {expenses[argmax(prices)]}.")
        print(f"5. The min expense is {min_expense}.")
    else:
        print("You don't have any expenses yet!")

def set_a_max_budget():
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

def see_categorized_sum():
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
                    sum_of_categ += expenses[i]['Price'] 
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

def export_expenses_as_txt_file():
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


# *****************************
# ******* The Main Loop *******
# *****************************
while True:
    print("What do you want to do?\n 1. Add a new Expense\n 2. See previous expenses\n 3. See the stats\n 4. exit\n 5. Set a max budget\n 6. Delete an expense\n 7. See categorized sum\n 8. Export expenses to a text file")
    user_input = input("What's on your mind? (1/2/3/4/5/6/7/8): ")
    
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
    elif user_input == '7':
        see_categorized_sum()
    elif user_input == '8':
        export_expenses_as_txt_file()


