num=[2,1,3,1,2,8]
largest=num[0]
for i in num:
    if i > largest:
        largest=i

print("largest number",largest)