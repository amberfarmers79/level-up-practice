#review monthly lead volume to determine if client review is warranted
client_needs_review = 0
count = 0
print('Before')
for monthly_lead_volume in [3, 15, 55, 105, 65]:
    count = count + 1
    if monthly_lead_volume > 25:
        client_needs_review = client_needs_review + 1
        print('Meets threshold for review', monthly_lead_volume)
print('After:', client_needs_review, 'clients need review of', count)