expenses= [1,2]                                 #Here is the Ticket of 244 on Day 06 
Budget=10
warningg=8
total=0
maxi=0
for i in range(len(expenses)):
     total+=expenses[i]
     maxi=max(maxi,expenses[i])

print("The sum of expenses:", total)               #Why i am taken the statement in the coded order Here
print("The Max Value in the Expenses:", maxi)      # Firstly i went to up to check the Total Sum is available budget
                                                   #if total sum values is not Greater then that budget check for the warninng
if(total > Budget):                               # possiblility and then if that all are okay within the budget simply printing
     print("Over the Budget")                     # the Fine Thats it
elif( total >= warningg):
     print("Close to the Budget")
else:
     print("Fine")     