import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt

img = cv.imread("2022-04-16.png")
print(img.shape)
# 转变灰色图片
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
print(gray .shape)

# 转变数据类型为 floar32
gray = np.float32(gray)

# 角点检测
# dst=cv.cornerHarris(src, blockSize, ksize, k)
dst = cv.cornerHarris(gray, 2, 3, 0.04)
print(dst)
print(dst.shape)
print(dst.max())
# 角点筛选,将差异较大的值改红色点
img[dst > 0.001*dst.max()] = [0, 0, 255]  # RGB 时[0,0,255]为红色； BGR时[0,0,255]为蓝色

plt.figure(figsize=(10, 8), dpi=100)
plt.imshow(img[:, :, ::-1])  # [:,:,::-1])反转读取矩阵
plt.show()

