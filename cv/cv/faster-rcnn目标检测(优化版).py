import cv2
import numpy as np

# 类别100类
classes = ["person", "bicycle", "car", "motorcycle", "airplane",
                   "bus", "train", "truck", "boat", "traffic light",
                   "fire hydrant", "background", "stop sign", "parking meter",
                   "bench", "bird", "cat", "dog", "horse", "sheep", "cow",
                   "elephant", "bear", "zebra", "giraffe", "background",
                   "backpack", "umbrella", "background", "background",
                   "handbag", "tie", "suitcase", "frisbee", "skis",
                   "snowboard", "sports ball", "kite", "baseball bat",
                   "baseball glove", "skateboard", "surfboard", "tennis racket",
                   "bottle", "background", "wine glass", "cup", "fork", "knife",
                   "spoon", "bowl", "banana", "apple", "sandwich", "orange",
                   "broccoli", "carrot", "hot dog", "pizza", "donut", "cake",
                   "chair", "couch", "potted plant", "bed", "background",
                   "dining table", "background", "background", "toilet",
                   "background", "tv", "laptop", "mouse", "remote", "keyboard",
                   "cell phone", "microwave", "oven", "toaster", "sink",
                   "refrigerator", "background", "book", "clock", "vase",
                   "scissors", "teddy bear", "hair drier", "toothbrush",
                   "background" ]

# 导入图片
img_cv2 = cv2.imread("page5.png")
h, w, _ = img_cv2.shape

# 导入模型
pb_file = 'D:/cv/frozen_inference_graph1.pb'
pbtxt_file = 'D:/cv/faster_rcnn_resnet50_coco_2018_01_28.pbtxt'
net = cv2.dnn.readNetFromTensorflow(pb_file, pbtxt_file)

# 目标检测
net.setInput(cv2.dnn.blobFromImage(img_cv2, size=(300, 300), swapRB=True, crop=False))
detections = net.forward()  # 开始目标检测

print(detections.shape)  # (1, 1, 100, 7) 100表示100个物体的锚框信息
print(detections.shape[2])
print(detections[0, 0, 0, :])

count=0
for i in range(0, detections.shape[2]):
    confidence = detections[0, 0, i, 2]
    if confidence > 0.7:#置信度设置为0.45
        classID = classes[0]  # 获取类别
        print(classID)#查看类别的名称
        confs = confidence  # 获取类别的置信度
        box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])  # 框的位置
        (startX, startY, endX, endY) = box.astype('int')  # 取整
        cv2.rectangle(img_cv2, (startX, startY), (endX, endY), (255, 0, 0), 3)  # 画框
        # 字体标注 putText（#图片， 添加的文字， 位置， 字体， 字体大小 ，字体颜色， 字体粗细，）
        text = "{:.3f}%".format(confidence * 100)  # 获取置信度的值
        y_conf = startY - 10 if startY - 10 > 10 else startY + 10  # 获取置信度的值的y坐标
        cv2.putText(img_cv2, text, (startX + 5, y_conf), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)  # 给框加上置信度的值

        y_class = startY + 20 if startY - 10 > 10 else startY + 10  # 获取置信度的值的y坐标
        cv2.putText(img_cv2, classID, (startX + 5, y_class), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0),2)  # 给框加上置信度的值
        count=count+1
print("画面中的人数：",count)
# 可视化
cv2.imshow('faces', img_cv2)
cv2.waitKey(0)