
savings_goals_db = {}
goal_id_counter = 1

from datetime import datetime


def set_savings_goal(user_id, target_amount, target_date):
    global goal_id_counter
    global savings_goals_db

    new_goal = {
        "user_id": user_id,
        "target_amount": target_amount,
        "target_date": target_date,
        "amount_saved": 0
    }

    savings_goals_db[goal_id_counter] = new_goal
    current_id = goal_id_counter
    goal_id_counter += 1
    return current_id


def update_savings_progress(goal_id, amount):
    global savings_goals_db
    if goal_id in savings_goals_db:
        savings_goals_db[goal_id]["amount_saved"] += amount
        print(f"Updated goal {goal_id}: amount_saved = {savings_goals_db[goal_id]['amount_saved']}")
    else:
        print("Goal ID not found.")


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


goal_id = set_savings_goal("user123", 5000, "2025-12-31")
update_savings_progress(goal_id, 1500)
print(savings_goals_db)

status = getSavingsGoalStatus("user123", goal_id)
print("\nGoal Status:")
print(status)

sendSavingsGoalNotification("user123", goal_id)
