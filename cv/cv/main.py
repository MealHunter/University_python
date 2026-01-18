import numpy as np
import tensorflow
import cv2

dnnet=cv2.dnn.readNetFromTensorflow('D:/cv/opencv_face_detector_uint8.pb',
                                    'D:/cv/opencv_face_detector.pbtxt')

#导入图片
img=cv2.imread("meixi.png")
print(img.shape)
h,w=img.shape[:2]
print(h,w)

#图像预处理，获取图像最佳的精度，对通道使用均值减法，将图片调整为（300，300）的BGR图片
blob=cv2.dnn.blobFromImage(img,1.0,(300,300),[104.,117.,123.],False,False)
print(blob.shape)

#调用算法做目标检测
dnnet.setInput(blob)  #将图片放到SSD算法模型中
detections=dnnet.forward()#使用SSD算法对图片进行人脸检测，获取先验框置信度
# print(detections)

print(detections.shape)
# (1, 1, 200, 7)  200表示有200个先验框   7表示先验框的信息
print(detections[0,0,1,:])
# [0.         1.         0.99558794   0.1381142  0.10819446 0.2014132  0.25519902]
#图像序号     标签          置信度         |后四个是缩放过的坐标|

# 查看置信框IOU
# print(detections[0,0,0,2])#获取到置信度
# print(detections[0,0,0,3])#获取到位置

detected_face=0
for i in range(0,detections.shape[2]):
    print(detections[0,0,i,2])
    confidence=detections[0,0,i,2]#获取到200个置信度的值
    if confidence>0.7:#筛选出较大的置信度
        detected_face+=1
        print(detected_face)
        box=detections[0,0,i,3:7]*np.array([w,h,w,h])#获取到较大的置信度的坐标
        (startX,startY,endX,endY)=box.astype('int')#将坐标值转换为整型

        #绘制检测结果和置信度
        text="{:.3f}%".format(confidence*100)    #置信度的值
        y=startY-10 if startY-10>10 else startY+10    #置信度的值在图片中的位置
        cv2.rectangle(img,(startX,startY),(endX,endY),(255,0,0),3)     #在图片中生成较大置信度的框
        cv2.putText(img,text,(startX,y),cv2.FONT_HERSHEY_SIMPLEX,0.9,(0,0,255),2)   #输出置信度的值

#可视化
cv2.imshow('faces',img)
cv2.waitKey(0)
