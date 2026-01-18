#list的操作运算
a=[1,2,3]
print(a+[4,5,6])
print(4 in a)
print(1 in a)
print(a==[4,5,6])
print(a==[1,2,3])
print(a>[4,5,6])
print(a>[1,2,3])
print(a>=[1,2,3])

a+=[4,5]
print(a)

a*2       #因为没有给予赋值所以列表不变
print(a)

a*=2
print(a)

a!=[3,4,5]
print(2*a)