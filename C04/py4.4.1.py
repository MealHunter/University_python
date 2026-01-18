#
def getchange(*arg):
    print(arg)#不定参数用*arg表示，表示一个元组

getchange(1,2,3)
getchange("a","b")
#累加所有参数的函数
def addall(*arg):
    total=0
    for arg_one in arg:
        total+=arg_one
    return total

print(addall(1,2,3,4))
print(addall(1,2,3,4,8,9))

#lambda函数
b=lambda a,b:a+b
print(b(1,2))

g=lambda x,y=0,z=0:x+y+z
print(g(4,5,6))

