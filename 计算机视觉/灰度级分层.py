#灰度级分层
#图像增强，用于医疗图像识别上
#分段线性变换函数可以增强图像各部分的反差，增强感兴趣的灰度区间，抑制不感兴趣的灰度区间
import cv2 as cv
from matplotlib import pyplot as plt

img=cv.imread('pag3.png',0)
print(img)
print(img.shape)

a,b=100,240

imglayer1=img.copy()


imglayer1[(imglayer1[:,:]<=a) | (imglayer1[:,:]>=b)]=0
imglayer1[(imglayer1[:,:]>a) & (imglayer1[:,:]<b)]=255

plt.subplot(2,1,1)
plt.imshow(img,'gray')

plt.subplot(2,1,2)
plt.imshow(imglayer1,'gray')

plt.show()