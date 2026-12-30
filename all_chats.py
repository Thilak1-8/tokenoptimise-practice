chats = [
    {"topic": "Refund", "tokens": 2000, "status": "open"},
    {"topic": "Invoice", "tokens": 1500, "status": "closed"},
    {"topic": "Login", "tokens": 1800, "status": "open"},
    {"topic": "Delay", "tokens": 1200, "status": "pending"},
    {"topic": "Address", "tokens": 900, "status": "open"},
]

chats.append({"topic": "Cancellation", "tokens": 1100, "status": "pending"})

for chat in chats:
    print(chat["topic"])

for chat in chats:
    print(chat["topic"], chat["tokens"])
