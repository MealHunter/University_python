#选择语句（if）
x=int(input("输入一个数字："))
if x<0:
    x=0
    print('不能小于0')
elif x==0:
    print(0)
elif x%2==1:
    print("单数")
else:
    print("其他")