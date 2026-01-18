#基本思路：噪声源+图像=新的图像
import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img = cv.imread('huozai.PNG', 0)#读取灰度图像

#创建与原图维度相同的指数噪声源
img_exponential = np.random.exponential(10, img.shape)
print(img_exponential.shape)
print(img.shape)

#给图片增加噪声源
new_img = img+img_exponential

#归一化【0-255】，因为两个数组相加，像数值超过了255
img_Enoise = np.uint8(cv.normalize(new_img, None, 0, 255, cv.NORM_MINMAX))
print(img_Enoise)

plt.subplot(2, 1, 1)
plt.imshow(img)

plt.subplot(2, 1, 2)
plt.imshow(img_Enoise)

plt.show()
