#opencv常规操作
#操作一：绘制直线：cv2.line(img,star,end,color,thickness)
import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
img=np.zeros((256,256,3),np.uint8)
star=(0,0)
end=(500,500)
cv.line(img,star,end,(255,0,0),thickness=8)
cv.line(img,(60,100),(160,50),(255,0,0),thickness=8)
cv.imshow('image',img)
cv.waitKey(0)

#操作二：画圆：cv.circle(img,center,radius,color,thickness=1,lineType=LINE_8,shift=0)
cv.circle(img,(128,128),20,(255,0,255),thickness=4)
cv.imshow('image',img)
cv.waitKey(0)

#操作三，图片颜色的通道转换（由BGR转为RGB）
img=cv.imread('2022-04-16.png',1)
img_1=cv.cvtColor(img,cv.COLOR_BGR2RGB)
plt.imshow(img_1)
plt.show()

# 加载灰色图片
img_2 = cv.imread("2022-04-16.png",1)
img_2 = cv.cvtColor(img_2,cv.COLOR_BGR2GRAY)
plt.imshow(img_2)
plt.show()

# 形状中包括行数、列数和通道数
print(img_2.shape)

# 截取ROI:截取图片
part_1 = img_1[0:150,0:100]
plt.imshow(part_1)
plt.show()

#通道分割 B G R通道
img_3=cv.imread("2022-04-16.png",1)
b,g,r=cv.split(img_3)

plt.figure(figsize=(12,12))
plt.subplot(411)#第四行一列  第一个位置
plt.imshow(img_1)

plt.subplot(412)
plt.title("tongdao_b")
plt.imshow(b)

plt.subplot(413)
plt.title("tongdao_g")
plt.imshow(g)

plt.subplot(414)
plt.title("tongdao_r")
plt.imshow(r)
plt.show()

# 只保留原图中的蓝色部分
low_blue = np.array([20,60,60])
upper_blue = np.array([130,255,255])

img_4 = cv.imread("2022-04-16.png",1)
hsv = cv.cvtColor(img_4,cv.COLOR_BGR2HSV)   # 转化为HSV
mask = cv.inRange(hsv,low_blue,upper_blue )
res = cv.bitwise_and(img_4,img_4,mask=mask)
res = cv.cvtColor(res,cv.COLOR_BGR2RGB)


# 不保留原图中的蓝色部分
low_blue = np.array([15,60,60])
upper_blue = np.array([130,255,255])

img_4 = cv.imread("2022-04-16.png",1)
hsv = cv.cvtColor(img_4,cv.COLOR_BGR2HSV)   # 转化为HSV
plt.subplot(311)
plt.imshow(hsv)
mask = cv.inRange(img_4,low_blue,upper_blue )
res = cv.bitwise_and(img_4,img_4,mask=mask)
res = cv.cvtColor(res,cv.COLOR_BGR2RGB)

plt.subplot(312)
plt.imshow(res)
plt.show()

plt.imshow(res)
plt.show()

#提取图片部分区域：使用切片的方式获取图片部分区域
part_img=img_4[:500,:500]
plt.imshow(part_img)
plt.show()
