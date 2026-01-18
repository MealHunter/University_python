import cv2
import matplotlib.pyplot as plt

#导入模型
pb_file = 'D:/cv/frozen_inference_graph1.pb'
pbtxt_file = 'D:/cv/faster_rcnn_resnet50_coco_2018_01_28.pbtxt'
net = cv2.dnn.readNetFromTensorflow(pb_file, pbtxt_file)

score_threshold = 0.3#设置置信度的数值

#导入图片
img_cv2 = cv2.imread("personanddog.png")
height, width, _ = img_cv2.shape
#目标检测
net.setInput(cv2.dnn.blobFromImage(img_cv2,
                                   size=(300, 300),
                                   swapRB=True,
                                   crop=False))
out = net.forward() #模型训练
print(out.shape)#(1，1，100，7)100表示100个物体的锚框信息

for detection in out[0, 0, :,:]:
    score = float(detection[2])#获取图片中框的置信度
    if score > score_threshold:
        left = detection[3] * width
        top = detection[4] * height
        right = detection[5] * width
        bottom = detection[6] * height
        cv2.rectangle(img_cv2,(int(left), int(top)),(int(right), int(bottom)),(23, 230, 210),thickness=2)

t, _ = net.getPerfProfile()
label = 'Inference time: %.2f ms' % \
            (t * 1000.0 / cv2.getTickFrequency())
cv2.putText(img_cv2, label, (0, 15),
            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255))


plt.figure(figsize=(10, 8))
plt.imshow(img_cv2[:, :, ::-1])
plt.title("OpenCV DNN Faster RCNN-ResNet50")
plt.axis("off")
plt.show()
