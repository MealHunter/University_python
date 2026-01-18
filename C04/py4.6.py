#函数作用域
var=[]

def test2():
    var=[1]
    var.append(1)
    return var
print(test2())
print(var)


def test3():
    var.append(2)
    return var

print(test3())
print(var)