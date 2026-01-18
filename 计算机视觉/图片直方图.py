#根据直方图的形态可以判断图像的质量，通过调控直方图的形态可以改善图片的质量
#cv.calcHist(images,channels,mask,histSize,ranges[, hist[,accumulate]])
import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img=cv.imread('huozai.PNG',0)
hist_img=cv.calcHist([img],[0],None,[256],[0,256])#图像直方图


plt.subplot(1,2,1)
plt.imshow(img,cmap='gray',vmin=0,vmax=255)

plt.subplot(1,2,2,xticks=[],yticks=[])
plt.axis([0,255,0,np.max(hist_img)])
plt.bar(range(256),hist_img[:,0])

plt.show()

#灰度图分布居中说明亮度正常，偏左说明亮度较暗，偏右说明亮度较高
#狭窄陡峭表面对比度降低，宽泛平缓表面对比度较高
