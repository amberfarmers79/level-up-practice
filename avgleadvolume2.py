#clean slate
#determine the average weekly lead volumne for a client
weekly_vol = list()
while True :
    volume = input('Enter weekly volume: ')
    if volume == 'done' : break
    value = float(volume)
    weekly_vol.append(value)

if len(weekly_vol) ==  0:
    print('No Leads')
    quit()
    
average = sum(weekly_vol) / len(weekly_vol)
print('Average weekly volume:', average, len(weekly_vol), 'weeks')