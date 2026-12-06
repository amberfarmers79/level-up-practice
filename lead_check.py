scores = [72, 55, 90]
hot = 0
for score in scores:
    if score >= 70:
        hot = hot + 1
    else: 
        print(f"Hot leads:", {hot})               