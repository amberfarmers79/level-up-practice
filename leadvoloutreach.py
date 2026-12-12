#determine who is eligible for custom outreach based on yesterday's transfers
while True:
    line = input('Leads transferred yesterday (or done): ')
    if line == 'done':                 # finished entering clients
        break
    transfers = float(line)            # turn the text into a number
#defines the threshold of what qualifies as a target
    if transfers < 50:                 # too small, skip to the next client
        continue
    print(transfers, 'transfers: target for custom outreach')
print('Client Targets Established')
