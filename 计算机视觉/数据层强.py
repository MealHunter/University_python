import cv2

#图片导入
imgGray = cv2.imread("pag3.png", flags=0)  # flags=0 读取为灰度图像
width, height = imgGray.shape[:2]  # 图片的高度和宽度


#图片分段线性灰度变换（写入实现代码）
a,b=100,240
imglayer1=imgGray.copy()


imglayer1[(imglayer1[:,:]<=a) | (imglayer1[:,:]>=b)]=0
imglayer1[(imglayer1[:,:]>a) & (imglayer1[:,:]<b)]=255


# //图片显示
cv2.imshow("DemoCrop", imglayer1)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令

# 【反向灰度处理】
#图片导入
import numpy as np
img = cv2.imread("pag3.png")  # 读取彩色图像(BGR)
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # 颜色转换：BGR(OpenCV) -> Gray
h, w = img.shape[:2]  # 图片的高度和宽度

# 反色变换处理【写入代码】
def img_inverse(input):
    output=np.max(img)-input
    return output

imgInv=img_inverse(imgGray)





#图像显示
cv2.imshow("DemoCrop", imgInv)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令