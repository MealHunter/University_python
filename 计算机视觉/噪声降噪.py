#【高斯噪声】
# 图片读取
import cv2
import numpy as np

img = cv2.imread("pag4.png", 0)  # flags=0 读取为灰度图像

#加入高斯噪声
mu, sigma = 0.0, 20.0
noiseGause = np.random.normal(mu, sigma, img.shape)
imgGaussNoise = img + noiseGause
imgGaussNoise = np.uint8(cv2.normalize(imgGaussNoise, None, 0, 255, cv2.NORM_MINMAX))



#图片结果显示
cv2.imshow("DemoCrop", imgGaussNoise)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令






#【降噪声】
# 图片读取
img = cv2.imread("pag4.png", flags=1)


#非线性滤波—双边滤波”降噪声处理
imgBiFilter = cv2.bilateralFilter(img, d=0, sigmaColor=100, sigmaSpace=10)
imgMeanFilter = cv2.pyrMeanShiftFiltering(img, sp=15, sr=20)



#图片结果显示
cv2.imshow("DemoCrop", imgMeanFilter)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令