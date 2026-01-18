#线性灰度变换将原始图像灰度值的动态范围按线性关系扩展到指定范围或整个范围
#线性灰度变换对图像的每一个像素做线性拉伸，可以凸显图像的细节，提高图像的对比度

import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img=cv.imread("heian.jpg",0)
# print(img.shape)
h,w=img.shape[:2]
new_img=np.empty((h,w),np.uint8)

for i in range(h):
    for j in range(w):
        new_img[i][j]=min(255,max(img[i][j]+200,0))

plt.subplot(2,1,1)
plt.imshow(img,'gray')

plt.subplot(2,1,2)
plt.imshow(new_img,'gray')

plt.show()