#client launch budget
leads = float(input('Enter Daily Lead Cap: '))
bid = float(input('Enter Launch Bid: '))
monthly_budget = (leads * bid) * 10
print('Budget:', monthly_budget * .5) #assuming 50% of budget, 20 day month, crediting 10 days