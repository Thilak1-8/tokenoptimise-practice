topics = ["Refund", "Invoice", "Login", "Delay", "Address"]

print(topics)
print(topics[0])
print(topics[-1])
print(topics[:3])
topics = ["Refund", "Invoice", "Login"]

print(topics)

topics.append("Delay")

print(topics)

topics[3]="Address"
print(topics)
topics[0]="Payment"
print(topics)

del topics[1]

print(topics) 
"""
chats = [
    {"topic": "Refund", "tokens": 2000},
    {"topic": "Invoice", "tokens": 1500},
]

chats.append({"topic": "Login"})
print(chats)

#print(chats[2]["topic"])   #The Difference About the Third Item is that here in third we have list of dict
#To Access this we pass Integers not strings---->TypeError

print(chats[2][0]) 

#The error appeared on the later print() line because the invalid list/dictionary 
#access was executed there, not on the earlier append or print lines.  

chat = {"topic": "Refund", "status": "open"}

del chat["status"]
del chat["status"]

print(chat)"""
