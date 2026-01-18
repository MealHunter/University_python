#循环语句中的else用法
for i in range(6):
    print(i)
else:
    print("ok")

for i in range(6):
    print(i)
else:
    print("ok")

for i in range(6):
    if i==4:
        continue
    print(i)
else:
    print("ok")

for i in range(6):
    if i==4:
        break
    print(i)
else:
    print("ok")