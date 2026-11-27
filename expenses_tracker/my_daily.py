all_expenses = []

def option():
    print("\n\n======= PERSONAL ExPENSE TRACKER =======\n")
    
    print(""" 
          1, Add Expenses
    
          2, View all expenses
    
          3, Calculate Total Expenses
    
          4, Check Remaining Balance
    
          5, Exit\n
       """)
    choice = input("ENTER YOUR CHOICE: ")
    print("selected choice: ",  choice)
    
    return choice


def add_expenses():
        expense_name = input("Enter expense name: ")
        try:
               expense_amount = int(input("Enter expense amount: "))
               if expense_amount > 0 :
                   expense_category = input("Enter expense category: ")
                   all_expenses.append({
                     "name": expense_name,
                     "amount": expense_amount,
                     "category": expense_category
    
                  })
    
                   print("\nExpenses Added successfuly! ")
               else:
                  print("Invalid amount! please enter an amount greater than zero")
        except ValueError:
                  print("please enter a valid number! ")


def view_expenses():
    if not all_expenses:
               print("No expenses recorded yet!")
    
    else:
        for expense in all_expenses:
               
          print("\nThe expense name is: ", expense ["name"]),
          print("\nThe amount is: ", expense ["amount"]) ,
          print("\nThe category is: ", expense ["category"])
    


       

def calculate_expenses():
    total_expenses = 0
    for expense in all_expenses:
       total_expenses = total_expenses + expense["amount"]
    return total_expenses 
  

def remaining_balance():
    global budget
    total_expenses = calculate_expenses()
    remaining_balance = budget - total_expenses
    
    if remaining_balance < 0 :
        print("you have exceeded your budget by: ", abs(remaining_balance))

        while True:
             select = input("Do you want to increase your budget? (yes/No) : ")
             if select.lower() == "yes":
                  
              while True: 
                  try:
                      budget = int(input("Enter your new budget: ")) 
                      if budget > 0:     
                         print("New Budget: ", budget)
                         print("New Remaining_balance:", budget - total_expenses)
                         break

                      else :
                          print("Budget must be greater than zero! ")   
                  except ValueError:  
                       print("Enter a valid number ! ")  
              break            

             elif select.lower() == "no" :
                    print("your budget has not been changed.") 
                    break 
             else:
                print("please enter yes or no.")   
           
    else:    
         print("Remaining Balance : ", remaining_balance)
             
    

    
         

while True:
   try:
     budget = int(input("Enter your amountly budget: "))
     if budget > 0:
       break 

     else:
         print("Budget must be greater than zero! ")  

   except ValueError:
        print("Enter a valid number! ")

   
while True:
   
   choice = option()

   if choice == "1":
      add_expenses()


   elif choice == "2":
       view_expenses()
         

   elif choice == "3" :
      print("Total expenses: ", calculate_expenses())           
                        
    
    
    
   elif choice == "4" :
       remaining_balance()
       


   elif choice == "5" :
       print("Thank you for using Expense tracker! ")    
       break

   else:
       print("Invaild input! Enter a number between 1 and 5.")