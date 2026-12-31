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