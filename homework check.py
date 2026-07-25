total_homework=4
original_count=total_homework
print (f"You have {original_count} assignments to complete!\n")

completed_count=0
task_num=1


while task_num<=total_homework:
    if task_num==1: next_task="Math worksheet"
    elif task_num==2: next_task="Science reading"
    elif task_num==3: next_task="English writing"
    else: next_task="History reading."
    answer= input(f"Have you finished the {next_task}? Write Yes or No.")
    if answer==("yes"):
        task_num+=1
        completed_count+=1
        print ("Great job! Now go do the next task.")
    else:
        print ("You didn't finish the task? check again later.")
    print ("Task completed", completed_count)
    
print ("======All assignments completed! Great Job!======")
print ("You have completed all your homework tasks for the day. great job\n")

print ("Chore Checklist summary:")
print (original_count)
print (task_num)
print (completed_count)