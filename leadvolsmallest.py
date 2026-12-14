#determine lowest lead volume
smallest_so_far = None
print ('Before', smallest_so_far)
#list of lead volume by week
for lead_volume in [5, 25, 97, 7, 4, 21] :
    if smallest_so_far is None :
        smallest_so_far = lead_volume
    elif lead_volume < smallest_so_far :
        smallest_so_far = lead_volume
    print(smallest_so_far, lead_volume)

print('After', 'Lowest lead volume is', smallest_so_far)