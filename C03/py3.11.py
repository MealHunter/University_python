#list comprehension的用法
a=[1,2,3,4,5]
print([k*5 for k in a])
print([k*5 for k in a if a!=3])
print([k*5 for k in a if k!=3])

b=['A','b','cd','e']
print([k.upper()   for k in b])