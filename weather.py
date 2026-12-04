lead_status = ['Open', 'Open', 'Closed', 'Lost', 'New']

for status in lead_status:
    print('Checking a lead:', status)
    if status == 'Closed':
        print('Found a closed deal! Stopping here.')
        break
    

