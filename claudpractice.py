#bonus pay kicker tiers
def kicker(exceeded_quota):
    if exceeded_quota >= 1.0:
        return '$15000'
    elif exceeded_quota >= .75:
        return '$10000'
    elif exceeded_quota >= .50:
        return '$5000'
    elif exceeded_quota >= .25:
        return '$2500'
    elif exceeded_quota >= .10:
        return '$500'
    else:
        return 'Not Eligible for Kicker, work harder next time'
#run through scenarios
try:
    exceeded_quota = float(input('Enter percentage exceeded quota: '))
except: 
    print('Invalid Entry')
    quit()
#display if eligible for kicker and how much
print(kicker(exceeded_quota))
    
