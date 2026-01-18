#列表
a=['spam','egg',100,1234]
print(a[0])
print(a[3])
print(a[-2])
print(a[1:-1])
print(a[:2]+['bacon',2*2])
print(3*a[:3]+['Boe!'])
#列表可以改变独立元素的值
a[2]=a[2]+23
print(a)
#替换列表项
a[0:2]=[1,12]
a=[1,12,123,1234]
#移动列表项
a[0:2]=[]
print(a)
#Insert some:
a[1:1]=['bletch','xy777']
print(a)
a[:0]=a  #在开始处插入
print(a)
