

def expense_tracker():
    print("********")
    print("Welcome to the ULTIMATE expense tracker")
    print("You are using expense tracker V 1.0.0.0.0.1")
    print("********")

    expenses = []
    valid_inputs = ['1', '2', '3']
    a = True

    while True:
        print("What do you want to do?\n 1. Add a new Expense\n 2. See previous expenses\n 3. exit")
        user_input = input("What's your choice baby? (1/2/3): ")

        if user_input not in valid_inputs:
            print('Enter valid input!')

        elif user_input == '3':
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
            # print(expenses)
            print("Previous Expences:")
            print()
            for i, ex in enumerate(expenses, start = 1):
                print(f"Expense No. {i}: Is in category {ex['Category']}. You baught {ex['Amount']} for {ex['Price']}.\n")



expense_tracker()



        