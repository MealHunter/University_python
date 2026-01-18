import cv2

#图片读取
img=cv2.imread('pag1.png',1)
#图片标注
star=(30,0)
end=(30,120)
cv2.line(img,star,end,(255,0,0),thickness=3)
star=(180,0)
end=(180,120)
cv2.line(img,star,end,(255,0,0),thickness=3)
star=(30,0)
end=(180,0)
cv2.line(img,star,end,(255,0,0),thickness=3)
star=(30,120)
end=(180,120)
cv2.line(img,star,end,(255,0,0),thickness=3)

#图片显示
cv2.imshow("DemoCrop", img)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令


# 【裁剪部分代码】

import cv2
#图片读取
img=cv2.imread('pag1.png',1)

#图片裁剪
xmin, ymin, w, h = 30, 0, 150, 120  # 矩形裁剪区域 (ymin:ymin+h, xmin:xmin+w) 的位置参数
imgCrop = img[ymin:ymin + h, xmin:xmin + w].copy()  # 切片获得裁剪后保留的图像区域

#图片显示
cv2.imshow("DemoCrop", imgCrop)  # 在窗口显示 彩色随机图像
key = cv2.waitKey(0)  # 等待按键命令