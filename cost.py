# The Flow of the Ticket A1 is that :
# Firstly take two varaibles like monthyly cost and target 
# then based on the monthly cost value print the appropriate msg to it

monthly_cost=18000
target=20000

if monthly_cost > 50000:
    print("Very High")
elif(monthly_cost > target and monthly_cost <=50000):
    print("Over the target")
else:
    print("Within the Target")        