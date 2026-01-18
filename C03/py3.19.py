a=set([1,2,3,4])
b=set([2,3,5,6])

print(a.difference(b))#即为减法运算
print(a-b)
print(a|b)#元素合并
print(a&b)#求公有元素
print(a^b)#两个元素中不为交集的元素
print(a>=b)#判断是否为子集