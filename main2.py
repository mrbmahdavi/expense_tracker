

def expense_tracker():
    print("********")
    print("Welcome to the ULTIMATE expense tracker")
    print("You are using expense tracker V 1.0.0.0.0.1")
    print("********")

    expenses = []
    valid_inputs = ['1', '2', '3','4', '5']
    a = True

    while True:
        print("What do you want to do?\n 1. Add a new Expense\n 2. See previous expenses\n 3. See the stats\n 4. exit\n 5. Set a max budget\n 6. Delete an expense")
        user_input = input("What's your choice baby? (1/2/3/4/5/6): ")

        if user_input not in valid_inputs:
            print('Enter valid input!')

        elif user_input == '4':
            break
        elif user_input == '1':
            new_expense = {}
            i = 0
            new_category = input("Where did you spend the money?")
            new_price = float(input("How much did you spend?"))
            new_amount = int(input("How many did you buy?"))

            new_expense['Category'] = new_category
            new_expense['Price'] = new_price
            new_expense['Amount'] = new_amount

            expenses.append(new_expense)
            

            print('New Expence added baby!')

        elif user_input == '2':
            if expenses:
                print("Previous Expences:")
                print()
                for i, ex in enumerate(expenses, start = 1):
                    print(f"Expense No. {i}: Is in category {ex['Category']}. You baught {ex['Amount']} for {ex['Price']}.\n")
            else:
                print("You don't have any expenses yet!")

        elif user_input == '3':

            sum_of_expenses = 0
            num_of_expenses = 0
            max_expense = 0
            min_expense = 0
  

            for dic in expenses:
                for key, value in dic.items():
                    if key == 'Price':
                        sum_of_expenses += value
                        num_of_expenses += 1
                    if key == "Price" and value >= max_expense:
                        max_expense = value 
                    if key == "Price" and value <= min_expense:
                        min_expense = value
                    
            print(f"1. The sum of expenses are: {sum_of_expenses}")
            print(f"2. The number of the expenses are: {num_of_expenses}")
            print(f"3. The average of expenses are: {sum_of_expenses / num_of_expenses}")
            print(f"4. The max expense is {max_expense}.")
            print(f"5. The min expense is {min_expense}.")

        elif user_input == '5':
            new_budget = float(input("What is your current budget?: "))
            sum_of_expenses = 0
            for dic in expenses:
                for key, value in dic.items():
                    if key == 'Price':
                        sum_of_expenses += value
            if sum_of_expenses == new_budget:
                print("Your ends meet tight! Your spending exactly as much as you want!")
            elif sum_of_expenses > new_budget:
                print("Your ends doesn't meet! you are spending money more than you should!")
                print(f"Your spending this much more: {sum_of_expenses - new_budget}")
            elif sum_of_expenses < new_budget:
                print(f"You have room to breath! You can spend {new_budget - sum_of_expenses} more.")

        elif user_input == '6':
            all_categories = []
            for dic in expenses:
                for key, value in dic.items():
                    if key == 'Category':
                        all_categories.append(value)

            print("These are your expenses:")
            for dic in expenses:
                print(f"Expense: Is in category {dic['Category']}. You baught {dic['Amount']} for {dic['Price']}.\n")
            which_epxense_to_delete = input("Which of these expenses do you want to delete? (Please enter the specific category name):")
            if which_epxense_to_delete not in all_categories:
                print("This is not in the expenses")
            else:
                expenses.remove()
        
                    



expense_tracker()



        