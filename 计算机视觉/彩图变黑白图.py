import cv2 as cv

img=cv.imread('2022-04-16.png',1)
img_1=cv.imread('2022-04-16.png',0)
cv.imshow('image',img)
cv.waitKey(0)
cv.imshow('image',img_1)
cv.waitKey(0)
#保存图片
#cv.imwrite('1.jpg',img_1)

