import cv2
import numpy as np
# xml文件的引入
face_xml = cv2.CascadeClassifier('D:\Anaconda3\Lib\site-packages\cv2\data/haarcascade_frontalface_default.xml')
eye_xml = cv2.CascadeClassifier('D:\Anaconda3\Lib\site-packages\cv2\data/haarcascade_eye.xml')
# 加载含有人脸的图片
img = cv2.imread('meixi.png')
cv2.imshow('src',img)
# 计算haar特征和对图像进行灰度转化gray
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
# 人脸识别的检测
faces = face_xml.detectMultiScale(gray,1.3,5)
print('face=',len(faces))#检测当前的人脸个数
# 绘制人脸，为检测到的每个人脸进行画方框绘制
for (x,y,w,h) in faces:
    cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)#人脸识别
    roi_face = gray[y:y+h,x:x+w]#灰色人脸数据
    roi_color = img[y:y+h,x:x+w]#彩色人脸数据
    # 1 gray
    eyes = eye_xml.detectMultiScale(roi_face)#眼睛识别，图片类型必须是灰度图
    print('eye=',len(eyes))#打印检测出眼睛的个数
    for (e_x,e_y,e_w,e_h) in eyes:#绘制眼睛方框到彩色图片上
        cv2.rectangle(roi_color,(e_x,e_y),(e_x+e_w,e_y+e_h),(0,255,0),2)
cv2.imshow('dst',img)
cv2.waitKey(0)
