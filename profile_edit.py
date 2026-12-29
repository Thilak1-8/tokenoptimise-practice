logger_user="Thilak"        #Here the flow is that checking the Correct user is edit their Profile
owner="Thilak"               # if the both the logger_user and Owner are same --> access the Edit option the user
                            # if not same we are disable the Edit option for the profile
if logger_user==owner:
    print("Show the edit Button")
else:
    print("No edit Button available")

message="Show the edit Button" if (logger_user==owner) else "No edit Button available"    

print(message)