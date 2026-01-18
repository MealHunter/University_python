#整型类型的创建和更改
a=3
print(id(a))#id存在内存中的编号的函数

a=4
print(id(a))

b=3
print(id(a))
id(b)

a=b+2
print(id(a))
id(a)