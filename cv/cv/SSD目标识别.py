#对图片内的物体进行检测识别
# 1导入图片、配置文件、权重文件、coco.name
# 2模型参数设置
# 3使用对象检测器，在图片上显示物体的位置，识别结果、置信度
import cv2

#导入能够识别物体的名称
classNames=[]
classFile='D:/cv/coco.names'
with open(classFile,'rt') as f:
    classNames=f.read().rstrip("\n").split('\n')
print(classNames)


#导入模型
configPath='D:/cv/ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt'
weightsPath='D:/cv/frozen_inference_graph.pb'

#模型参数设置
net=cv2.dnn_DetectionModel(weightsPath,configPath)
net.setInputSize(320,320)#输入尺寸的大小。
net.setInputScale(1.0/127.5)#设置帧（图像）的比例因子值。就是使用第二种归一化方式对图像进行处理
net.setInputMean((127.5,127.5,127.5))#设置帧（图像）的平均值。每一个通道都需要减去这个值


#导入图片
img=cv2.imread('person-and-dog.png')
img=cv2.resize(img,(0,0),None,0.8,0.8)
#使用模型在图像上显示物体位置，识别结果，置信度
classlds,confs,bbox=net.detect(img,confThreshold=0.5)#置信度的值0.5
print(classlds)#图片中有哪些物体
print(confs)#物体的置信度
print(bbox)#物体的坐标

# zip()函数将对象中对应的元素打包成一个个元组，然后返回由这些元组组成的列表
#zip从两个列表中迭代元素
for classid,confidence,box in zip(classlds.flatten(),confs.flatten(),bbox):
    text = "{:.3f}%".format(confidence * 100)  # 置信度的值
    cv2.rectangle(img,box,color=(0,255,0),thickness=2)#生成框把物体框起来
    cv2.putText(img,classNames[classid-1],(box[0]+10,box[1]+30),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),1)#在框中打印出物体种类
    cv2.putText(img, text, (box[0]+10,box[1]+50), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)#在框中打印出物体的置信度

#显示图片
cv2.imshow('img',img)
cv2.waitKey(0)

