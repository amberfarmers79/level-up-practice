#determine clients average daily transfer rate
count = 0
sum = 0
print ('Before', count, sum)
for daily_volume in [5, 4, 1, 5, 1, 3] :
    count = count + 1
    sum = sum + daily_volume
    print (count, sum, daily_volume)
print ('After', count, sum, sum / count)