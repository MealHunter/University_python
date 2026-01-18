import cv2
import numpy as np

#（1）读取能识别的物体名称
from opt_einsum.backends import torch

classNames = []
classFile = 'D:/cv/coco.names'
with open(classFile, 'rt') as f:
    classNames = f.read().rstrip('\n').split('\n')
print(classNames)

#（2）导入模型权重
configPath = 'D:/cv/ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt'
weightsPath = 'D:/cv/frozen_inference_graph.pb'

#（3）模型参数的设置
net = cv2.dnn_DetectionModel(weightsPath,configPath)
net.setInputSize(320, 320)
net.setInputScale(1.0/ 127.5)
net.setInputMean((127.5, 127.5, 127.5))

# 读取视频（视频源为视频文件）
video = cv2.VideoCapture("SSD视频源有猫出现.mp4")
fps = video.get(cv2.CAP_PROP_FPS)           # 读取视频帧速率
print(fps)
# 显示视频
while True:
        success, img = video.read()     # 读取一帧视频(frame)，一帧就是一张图像(ret)
        if success == False:               #设置条件为“视频结束”退出
            break;
        classIds, confs, bbox=net.detect(img,confThreshold=0.6) #将图片放入到模型里进行计算，返回类别，置信度，先验框
        print(classIds)
        print(confs)
        print(bbox)
        try:
            for classid, confidence, box in zip(classIds.flatten(), confs.flatten(), bbox):
                text = "cat"
                cv2.rectangle(img, box, color=(0, 0, 255), thickness=2)  # 标框
                # cv2.putText(img, classNames[classid - 1], (box[0] + 10, box[1] + 30),  # 标类
                #             cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
                if(classNames[classid - 1]=="cat"):
                    cv2.putText(img, text, (box[0] + 10, box[1] + 30),  # 标类
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            imgs = cv2.resize(img, (800, 500))  # 重置图片大小
            cv2.imshow("myframe", imgs)  # 显示
            cv2.waitKey(int(15 / fps))  # 用帧率来计算显示帧间隔
        except:
            continue
        # for classid, confidence, box in zip(classIds.flatten(), confs.flatten(), bbox):
        #     cv2.rectangle(img, box, color=(0, 0, 255), thickness=2)  # 标框
        #     cv2.putText(img, classNames[classid - 1], (box[0] + 10, box[1] + 30),  # 标类
        #                 cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        # imgs = cv2.resize(img, (800, 500))  # 重置图片大小
        # cv2.imshow("myframe", imgs)  # 显示
        # cv2.waitKey(int(60/fps))      # 用帧率来计算显示帧间隔
cv2.destroyAllWindows()

# classIds.flatten()：将多维转变为1维。[27,62,62,72,72,72,74,76,76]