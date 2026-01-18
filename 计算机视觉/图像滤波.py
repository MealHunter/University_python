import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt

img=cv.imread('2022-04-16.png',1)
img=cv.resize(img,None,fx=0.8,fy=0.8)
kernel=np.ones((5,5),np.float32)/25
dst=cv.filter2D(img,-1,kernel)
cv.imshow("img",img)
cv.imshow("dst",dst)
cv.waitKey()