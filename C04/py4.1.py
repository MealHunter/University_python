#列表的复制
a=[1,2,3,4]
b=a
print(id(a))
print(id(b))
print(a.pop())

print(a)
print(b)

a=[1,2,3,4]
b=a[:]
print(id(a))
print(id(b))
print(a.pop())

print(a)
print(b)