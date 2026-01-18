# 【一、翻转】
#图片读取
import cv2
import numpy as np
img = cv2.imread("pag2.png")  # 读取彩色图像(BGR)
rows, cols, ch = img.shape


#图片翻转
imgFlip2 = cv2.flip(img, 1)  # 水平翻转





#图片显示
cv2.imshow("DemoCrop", imgFlip2)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令



# 【二、平移】
#图片读取
img = cv2.imread("pag2.png")  # 读取彩色图像(BGR)
rows, cols, ch = img.shape


#图片平移
dx, dy = 100, 50  # dx=100 向右偏移量, dy=50 向下偏移量
MAT = np.float32([[1, 0, dx], [0, 1, dy]])  # 构造平移变换矩阵
dst = cv2.warpAffine(img, MAT, (cols, rows), borderValue=(255,255,255))  # 设置白色填充






#图片显示
cv2.imshow("DemoCrop", dst)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令





# 【三、旋转】
#图片读取
img = cv2.imread("pag2.png")  # 读取彩色图像(BGR)
rows, cols, ch = img.shape



#图片翻转

theta = np.pi / 8.0  # 顺时针旋转角度
cosTheta = np.cos(theta)
sinTheta = np.sin(theta)
MAT = np.float32([[cosTheta, -sinTheta, 0], [sinTheta, cosTheta, 0]])  # 构造旋转变换矩阵
dst = cv2.warpAffine(img, MAT, (cols, rows), borderValue=(255, 255, 255))  # 设置白色填充




#图片显示
cv2.imshow("DemoCrop", dst)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令