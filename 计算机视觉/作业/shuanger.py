import cv2
import numpy as np

cap = cv2.VideoCapture(r'C:\Users\彪\Desktop\实习材料模板\cheliang.mp4') #加载视频

bgsubmog = cv2.createBackgroundSubtractorMOG2() #去背景
kernel = cv2.getStructuringElement(cv2.MORPH_RECT,(5,5))  #设计形态学处理的kernel，5x5的矩形

min_w = 90
min_h = 90
cars = []         #存放有效车辆的数组
line_height = 400 #检测线高度
offset = 9.5#线的偏移量
carnum = 0        #统计车的数量

def center(x,y,w,h):
    x1 = int(w / 2)
    y1 = int(h / 2)
    cx = x + x1
    cy = y + y1
    return cx,cy

while True:
    ret, frame = cap.read()
    if (ret ==True):
        cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY) #灰度化
        blur = cv2.GaussianBlur(frame,(3,3),5) #去噪（高斯）
        mask = bgsubmog.apply(blur) #去背影
        erode = cv2.erode(mask,kernel) #腐蚀
        dilate =  cv2.dilate(erode,kernel,iterations=3) #膨胀，还原放大
        close = cv2.morphologyEx(dilate,cv2.MORPH_CLOSE,kernel,iterations=2) #闭操作，去掉物体内部的小块
        cnts, i = cv2.findContours(close, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE) #查找轮廓，就是找到每一个移动的汽车了
        #                             cv2.RETR_EXTERNAL    cv2.CHAIN_APPROX_SIMPLE
        cv2.rectangle(frame,(90,line_height),(1280,line_height),(0,255,0),3) #画一条检测线

        for (i,c) in enumerate(cnts): #i缩影值，c轮廓
            (x,y,w,h) = cv2.boundingRect(c)
            isValid = (w >= min_w) and (h >= min_h)
            if(not isValid):
                continue
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)
            cpoint = center(x,y,w,h)
            cars.append(cpoint)
            cv2.circle(frame,(cpoint),5,(0,0,255),-1)
            for (x,y) in cars:
                if((y > line_height - offset) and (y < line_height + offset)):
                    carnum +=1
                    cars.remove((x,y))
                    print(carnum)
        cv2.putText(frame,"Cars count:" + str(carnum),(500,60),cv2.FONT_HERSHEY_SIMPLEX,2,(255,0,0),5)

        cv2.imshow('abc',frame)
    key = cv2.waitKey(80)
    if(key == 27):
        break

cap.release()
cv2.destroyAllWindows()