# Dictionary to store all savings goals
savings_goals_db = {}

# Counter to assign unique IDs to each goal
goal_id_counter = 1

from datetime import datetime






# print_to_check
print(savings_goals_db)
print("Goal ID counter:", goal_id_counter)


#Step 2: Function to create a new savings goal
def set_savings_goal(user_id, target_amount, target_date):
    global goal_id_counter # allows us to update the counter
    global savings_goals_db # access the "database"
    
    # Create a new goal record
    new_goal = {
        "user_id": user_id,
        "target_amount": target_amount,
        "target_date": target_date,
        "amount_saved": 0
    }
    
    # Store the goal in the dictionary using the current counter as ID
    savings_goals_db[goal_id_counter] = new_goal
    
    # Save the current ID to return
    current_id = goal_id_counter
    
    # Increase the counter for the next goal
    goal_id_counter += 1
    
    # Return the unique goal ID
    return current_id

# Function to update savings progress
def update_savings_progress(goal_id, amount):
    global savings_goals_db
    if goal_id in savings_goals_db:
        savings_goals_db[goal_id]["amount_saved"] += amount
        print(f"Updated goal {goal_id}: amount_saved = {savings_goals_db[goal_id]['amount_saved']}")
    else:
        print("Goal ID not found.")
        
        
 # Function to get savings goal status
def getSavingsGoalStatus(userId, savingsGoalId):
     goal = savings_goals_db.get(savingsGoalId)
     
     if not goal:
         print("Goal not found")
         return
     
               
     progress = (goal['amount_saved'] / goal['target_amount']) * 100
     
     today = datetime.now().date()
     target_date = datetime.strptime(goal['target_date'], "%Y-%m-%d").date()
     days_left = (target_date - today).days
     
     return {
        'user': userId,
        'target_amount': goal['target_amount'],
        'amount_saved': goal['amount_saved'],
        'progress_percentage': progress,
        'days_left': days_left    
     }
     

# Function to send a notification
def sendSavingsGoalNotification(userId, savingsGoalId):
    goal = savings_goals_db.get(savingsGoalId)

if not goal:
        print(f"No goal found for ID {savingsGoalId}")
        return

    if goal['amount_saved'] >= goal['target_amount']:
        print("Goal already achieved. No notification needed.")
        return
    
    today = datetime.now().date()
    target_date = datetime.strptime(goal['target_date'], "%Y-%m-%d").date()
    days_left = (target_date - today).days

    if days_left <= 30:
        message = (
            f"Reminder for user {userId}: "
            f"Your savings goal {savingsGoalId} is due in {days_left} days. "
            f"You have saved {goal['amount_saved']} out of {goal['target_amount']}."
        )
          print("\n📩 Notification Sent:")
        print(message)
    else:
        print(f"No notification needed. Still {days_left} days remaining.")


# Test code
goal_id = set_savings_goal("user123", 5000, "2025-12-31")
update_savings_progress(goal_id, 1500)
print(savings_goals_db)

status = getSavingsGoalStatus("user123", goal_id)
print("\nGoal Status:")
print(status)

sendSavingsGoalNotification("user123", goal_id)
        
        
        
        
        
        
        
        
goal_id = set_savings_goal("user123", 5000, "2025-12-31")
update_savings_progress(goal_id, 1500)
print(savings_goals_db)







# Test creating a new savings goal
goal_id = set_savings_goal("user123", 5000, "2025-12-31")
print("New goal created with ID:", goal_id)
print(savings_goals_db)

        