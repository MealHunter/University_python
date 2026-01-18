#切片标识
a=['cat','Windows','defenestrate']
for x in a[:]:
    if len(x)>6:
       a.insert(0,x)#insert() 函数用于将指定对象插入列表的指定位置,0是插入位置，x是插入对象
print(a)