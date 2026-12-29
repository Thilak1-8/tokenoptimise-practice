# Here the Flow Will be Deciding the The No of topics to show in the appropriate Section Based on the available Topics count 
# if the Count is Less then or equal to 5 show in Primary else show it in General

topics = ["cricket","Software Engineer","Ai Engineer","FDE","Farmer","Indian Army"]
print(len(topics))
# Here The No shows that No of items Availble in the Topics
if(len(topics)<=5):
    print("Show in the Primary")
else:
    print("Send New Chat to General") 

print(len(topics[0]))   # Here The len show the No of Characters aVailabe in the first index topics