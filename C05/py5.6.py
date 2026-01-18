#数字图案总类修改
class numpic(object):
    def __init__(self):
        self.pic_list=[[''for i in range(9)] for x in range(9)]

def setpos(self,i,j):
    self.pic_list[i][j]='*'

def draw(self):
    return self.pic_list

def drawline(self,line):
    for step in range(9):
        self.setpos(line,step)

def drawrow(self,row,row_type):
    if row_type==0:
        for step in range(9):
            self.setpos(step,row)
    elif row_type==1:
        for setp in range(5):
            self.setpos(setp,row)
    else:
        for setp in range(4,9):
            self.setpos(setp,row)