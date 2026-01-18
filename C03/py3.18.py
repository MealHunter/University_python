#序列访问
bdict={1:'a',2:'b',3:'c',4:'d',5:'c'}
print(bdict.items())#items返回一个列表，列表是（key，value）的元组

for a in bdict.items():
    print(a)

for a in bdict.keys():
    print(a)

for a in bdict.values():
    print(a)

print(bdict.keys())