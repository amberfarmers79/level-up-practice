lead_status = ['Open', 'Lost', 'Open', 'Lost', 'New']

for status in lead_status:
    if status == 'Lost':
        print('Skipping a lost lead')
        continue
    elif status == 'New':
        print('Assign to team to call ASAP')  
        continue
    print('Sending follow-up to:', status)

    

