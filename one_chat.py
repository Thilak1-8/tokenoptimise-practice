# Convert the original list into a dictionary with the requested keys.
chat = {"topic": "Refund", "tokens": 2000, "status": "open"}
print(chat["tokens"])

# Reorder the keys and print the tokens again.
# The output is still 2000 because dictionary values are accessed by key,
# not by their position in the dictionary.
chat = {"status": "open", "topic": "Refund", "tokens": 2000}
print(chat["tokens"])
