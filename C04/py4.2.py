#break和continue的区别
for i in range(6):
    if i==4:
        break
    print(i)
for i in range(6):
    if i==4:
        continue
    print(i)
while i<6:
    print(i)
    i+=1
    if i==4:
        break
while i<6:
    print(i)
    i+=1
    if i==4:
        continue