def getall():
    lis=[]
    for i in range(1,10):
        for j in range(1,i+1):
            lis.append(str(i)+"*"+str(j)+"="+str(i*j))
    return lis
def printTab(lis,order='A'):
    cpLis=lis[:]
    if order=='A':#顺序打印表格
        cpLis.reverse()#reverse是将列表中的元素倒置
        for i in range(1,10):
            while i>0:
                print("%s\t"%cpLis.pop(),end="")#pop（）是将元素一个一个输出屏幕上
                i=i-1
            print()
        else:#倒序打印表格
            for i in range(1,10):
                while (10-i>0):
                    print("%s\t"%cpLis.pop(),end="")
                    i=i+1
                print()


if __name__=='__main__':
    lis=getall()
    printTab(lis,'A')
    print("\n"*2)
    printTab(lis,"B")
