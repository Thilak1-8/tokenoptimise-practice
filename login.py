saved_user_name="Thilak"     #Here the Flow will be first user provide the Credentilas
saved_password=9014029436    #Then that Credentails are used to match the vales that present in app db or cotrrect values
tries=6                      #if correct login and navigate to dashboard
                             # if tries> 5 we are print the msg in terminal that wait for 30 minutes and try
                             #if wrong crendentials we print Wrong Crendentials as the message
user_name="Thilak"
password=9014029436
    
if tries>5:
    print("Too Many Attempts! please try again After 30 minutes")

elif(saved_user_name==user_name and saved_password==password):
    print("You logged in  and Navigating You to The Dashboard")
    
else:
    print("Wrong Credentails! please Check it.") 

