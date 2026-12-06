bounty = 150
rep_level = input('Enter group (Director, Outbound, Inbound): ')
if rep_level == 'Director':
    pay = bounty * 1.0
elif rep_level == 'Outbound':
    pay = bounty * 0.75
elif rep_level == 'Inbound':
    pay = bounty * 0.50
else:
    pay = "N/A"
deals = int(input('How many deals: '))
total = pay * deals
print('Total Bounty Due:', total)
