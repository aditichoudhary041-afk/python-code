import json
class Expensetracker:
    def __init__(self):
        self.expense=[]
        self.budget=0
        self.load_expenses()

    def display_menu(self):
        print("="*40)
        print("      persnol finance tracker")
        print("="*40)


        print("1.add expense")
        print("2.view expense")
        print("3.view total expense")
        print("4.view monthly budget")
        print("5.check remaining budget")
        print("6.exit")

    def add_expense(self):
        item=input("enter expense name:")  
        amount=float(input("enter expense amount:"))
        category=input("enter expense category:")

        expense={
            "item":item,
            "amount":amount,
            "category":category,
        }  

        self.expense.append(expense)
        print("expense added successfully!")

    def view_expense(self):
        if not self.expense:
            print("No expense added yet.")
            return
        print("\n--YOUR EXPENSES--")

        for expense in self.expense:
            print(
                expense["item"],
                "₹",expense["amount"],
                "-",expense["category"]

            )

    def total_expense(self):
        total=0

        for expense in self.expense:
         total+=expense["amount"]

        print("Total Expense is:₹",total)        

    def set_budget(self):
        self.budget=float(input("Enter the monthly budget:₹"))
        print("monthly budget set succesfully:")


    def check_remaining_budget(self):
        total=0
        for expense in self.expense:
            total+=expense["amount"]

        remaining=self.budget-total
        print("remaining budget₹:",remaining)        

    def run(self):
        while True:
            self.display_menu()
            choice=input("enter your choice (1-6):")    

            if choice=="1":
                self.add_expense()

            elif choice=="2":
                self.view_expense()    

            elif choice=="3":
                self.total_expense()

            elif choice=="4":
                self.set_budget()

            elif choice=="5":
                self.check_remaining_budget()

            elif choice=="6":
                self.save_expenses()
                print("thankyou for using persnol finance tracker:")
                break
            else:
                print("invalid choice please try again")      


    def add_expense(self):
        item = input("Enter expense name: ")

        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

        except ValueError:
            print("Please enter a valid number.")
            return

        category = input("Enter expense category: ")

        expense = {
            "item": item,
            "amount": amount,
            "category": category
        }

        self.expense.append(expense)

        print("Expense added successfully!")   
        self.save_expenses()
        


    def save_expenses(self):
        with open("expenses.json", "w") as file:
            json.dump(self.expense, file, indent=4)

        print("Expenses saved successfully!")         


    def load_expenses(self):
        try:
            with open("expenses.json", "r") as file:
                self.expense = json.load(file)

        except FileNotFoundError:
            self.expense = []

        print("Expenses loaded successfully!")         

tracker=Expensetracker()
tracker.run()



