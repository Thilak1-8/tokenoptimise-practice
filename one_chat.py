# Convert the original list into a dictionary with the requested keys.
chat = {"topic": "Refund", "tokens": 2000, "status": "open"}
print(chat["tokens"])

# Reorder the keys and print the tokens again.
# The output is still 2000 because dictionary values are accessed by key,
# not by their position in the dictionary.
chat = {"status": "open", "topic": "Refund", "tokens": 2000}
print(chat["tokens"])


chats = [
    {"topic": "Refund", "tokens": 2000},
    {"topic": "Invoice", "tokens": 1500},
]

#print(chats["topic"]) #the Error is TypeError Means Indices are number only not string or anything one numbers 
print(chats[1]["topic"]) # correct Print Statement
#print(chats[3]["topic"]) # it shows indexError means that No available topics only less than 3 topics available in chat list
chat = {
    "topic": "Refund",
    "tokens": 2000,
    "agent": "Ramya",
}

print(chat)

chat["status"]="open" #Create
chat["tokens"]=2500     #update
del chat["agent"]      #Delete

chat["Topic"]="Invoice" #Every thing Works fine Here ,We are Create Another Key value into
#into chat Dict.it Assumes topic and Topic are different Keys
print(chat)  #Read
