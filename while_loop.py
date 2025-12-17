# A while loop is a fundamental concept in programming 
# It's a control flow statement that allows you to repeatedly execute a code block of code as long as specified condition remains true

#Here's how it works:
1. Condition- The while loop starts by evaluating a boolean condition(True or false)
2. Execution- if the condition is true, the code block within the execution is executed.
3. Repetition- After the code block is executed, the condition is checked again. If it's still true, the code block is executed again.Process continues until it changes
4. Termination- Once the condition becomes false, the loop terminates and the program continues executing the code that follows the loop.

#Step 1-Define the problem- What are we trying to solve? What are we working on? Building an APP to help students reach their required steps
#Step 2-Design- start thinking about how to start coding the design
    #Basic task process 
    
    #Define the variables
    #Implement a loop
    #Motivate and Update user within the loop
    #Congratulate the User
    
#Step 3-Development- Lets start coding
     #Task 1-Define the variables-Variables defined at the start for simplicity
      goal-steps = 10000
      current_steps = int(input("Enter your starting step count: "))
      
      #Task 2- Implement a while loop
      while current_steps< goal_steps:
      # This while loop will tell the fitness app to look for how many steps are being entered.in this case, less than the variable goal steps
      
      #Task 3- Motivate and update user in the loop
      print('Keep going you are almost there!')
      current_steps = int(input('enter your current step count'))
      #This line prints a message based on your stepcount.If you are below the 10000 steps it will print a motivational message
      
      #Task4-Congratulate the user
      print('Congratulations! you have reached your daily step goal!)
      
      
#Step 4-Testing
     goal_steps = 10000
     current_steps = int(input('Enter your starting step count: '))

     while current_steps < goal_steps:
         print('Keep going you are almost there!')
         current_steps = int (input('Enter your current step count: '))
          print('Congratulations! you have reached your daily step goal!')
            
#Step 5- Deployment
# where are we sending this code?

#Step 6- Maintenance
# we are using code comments like this one here to maintain compliance, while writing code