class A(object):
    a=3

a=A()
print(a.a)
#添加代码
setattr(a,"new_member","新参数")
print(a.new_member)