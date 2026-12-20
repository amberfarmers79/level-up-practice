#clean slate
 #determine the average weekly volume and see if client is eligible for 1:1 review
weekly_vol = list()
while True:
    volume = input('Enter weekly volume: ')
    if volume == 'done' : break
    value = float(volume)
    weekly_vol.append(value)

if len(weekly_vol) == 0 :
    print ('No leads')
    quit()

average = sum(weekly_vol)/len(weekly_vol)

if average >= 25 :
    print('Eligible for 1:1 Call')
else:
    print('Send review via email')

print('Average weekly volume', average, len(weekly_vol), 'weeks')