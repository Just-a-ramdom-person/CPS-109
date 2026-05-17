num = 482376
sum = 0
temp = []
num = str(num)
for i in range(len(str(num))):
    temp.append(num[i])
print(temp)

for j in range(len(temp)):
    if int(temp[j]) % 2 == 1:
        sum += int(temp[j])

print(sum)