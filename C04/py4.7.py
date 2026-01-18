#八皇后问题的python回溯实现
#记录吃棋范围信息
def setdanger(chess,x,y):
    for col in range(len(chess)):
        for row in range(len(chess[0])):
            if col==x:
                chess[col][row]+=1
            elif row==y:
                chess[col][row]+=1
            elif col+row==x+y:
                chess[col][row]+=1
            elif col-row==x-y:
                chess[col][row]+=1
            else:
                pass
#清除吃棋位置信息
def erasedanger(chess,x,y):
    for col in range(len(chess)):
        for row in range(len(chess[0])):
            if col==x:
                chess[col][row]-=1
            elif row==y:
                chess[col][row]-=1
            elif col+row==x+y:
                chess[col][row]-=1
            elif col-row==x-y:
                chess[col][row]-=1
            else:
                pass
#安全位置的判断
def judgedanger(chess,x,y):
    if chess[x][y]==0:
        return True
    else:
        return False
#判断一行有无安全位置
def judgecol(chess,col):
    for row in range(len(chess[col])):
        if judgedanger(chess,col,row):
            break
    else:
        return False
    return True

def tryqueen(chess,col,flag,result):
    flag=True
    if col==8:
        print(result)
        result=[]
        flag=False
    else:
        if judgecol(chess,col):
            for row in range(len(chess[col])):
                if judgedanger(chess,col,row):
                    print("安全"+str(col)+":"+str(row))
                    setdanger(chess,col,row)
                    result.append((col,row))
                    tryqueen(chess,col+1,flag,result)
                    if flag==False:
                        erasedanger(chess,col,row)
                        result.pop()
        else:
            flag=False

if __name__=='__main__':
    chess=[[0 for x in range(8)] for x in range(8)]
    result=[]
    flag=True
    tryqueen(chess,0,flag,result)