   #onboarding review - touch points due
weekly_spend  = input('How much did they spend this week on leads ')

try:
    weekly_spend = float(weekly_spend)  
except:
    print ('Error, please enter their weekly spend no $')
    quit ()

if weekly_spend >= 1000:
    print ('Email, call, offer 1:1')
elif weekly_spend >= 500:
    print ('Email, call')
elif weekly_spend >= 100:
    print ('Email')
else:
    print ('No action due')