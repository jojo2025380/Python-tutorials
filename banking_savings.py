from datetime import datetime, timedelta

savings_goals = {}

def create_savings_goal():
    user_id = input ('Enter user ID:')
    target_amount = float(input('Enter Target Amount:'))
    target_date_str = input('Enter Target Date (DD-MM-YYYY): ')
    target_date = datetime.strptime(target_date_str, "%d-%m-%y")
    
    savings_goals[user_id] = {
        'target_amount': target_amount,
        "target_date": target_date,
        'amount_saved': 0.0,
        'status': "Active"
    }
        
    print("\nSavings Goal successfully created!")
 
 
 
   
def update_savings_progress():
      user_id = input("Enter user ID: ")
     
      if user_id not in savings_goals:
         print("No savings Goal found for this user ", user_id)
         return
      additional_amount = float(input ('Enter Amount to save :'))
      goal = savings_goals [user_id]
     
      goal['amount_saved'] += additional_amount
     
      if goal['amount_saved'] >= goal['target_amount']:
         goal['status'] = 'completed'
         print(' Congratulations You have achieved your saving goal!')
      else:
         print(f" Progress updated: Current savings: {goal['amount saved']}")
         
         
    
def check_goal_status():
          user_id = input('Enter user ID: ')
          if user_id not in savings_goals:
            print('No savings goal found for this user', user_id)
            return
          goal=savings_goals[user_id]
          if goal['status'] == 'Completed':
            print('Goal_status: COMPLETED, Congratulations! You have achieved your savings Goal!')
          else: 
            remaining = goal['target_amount'] - goal['amount_saved']
            print(f'Goal_status: Active- Remaining amount: {remaining}')
            
            
def send_deadline_notification():
          user_id = input('Enter user ID: ')
          if user_id not in savings_goals:
            print('No savings-goal for this user,', user_id)
            return
          goal = savings_goals[user_id]
          today = datetime.today()
          days_remaining = (goal['target-date'] - today).days
          remaining_amount = goal['target_amount'] - goal['amount_saved']
        
          if days_remaining <=5 and remaining_amount > 0:
            print("NOTIFICATION")
            print(f'Your savings goal Deadline is near!')
            print(f'Days left: {days_remaining}')
            print(f'Amount remaining:{remaining_amount}')
            print('Please try to save more before the deadline. /n')
            
          else:
            print('No notification needed at this time.')
            
    
def main():
          print('=== Savings Goal Tracking System')
        
        
          while True:
             print('/n Select an Option')
             print('1. Create Savings Goal')
             print('2. Update Savings Progress')
             print('3. Check Goal Status')
             print('4. Check for Deadline Notification')
             print('5. Exit')
         
         
             choice = input('Enter Your Choice: ')
             if choice == '1':
              create_savings_goal()
             
             if choice == '2':
              update_savings_progress()
             
             if choice == '3':
              check_goal_status()
             
             if choice == '4':
              send_deadline_notification()
             
             if choice == '5':
              print('Exiting System. Goodbye')          
             break
          
          else:
           print('Invalid Selection. Try again')
             
         # Run the programme    
          main()
       
            
        
         
             
     
 