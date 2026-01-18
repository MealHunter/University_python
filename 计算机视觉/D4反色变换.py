import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

#反色变换
#输出图片=最大值矩阵-输入图片矩阵
def img_inverse(input):
    output=np.max(img)-input
    return output

#程序入口
if __name__ == "__main__":
    img=np.array([[0,20,160],[45,60,100],[100,45,30]])
    print(img.shape)
    new_img=img_inverse(img)
    plt.subplot(2,1,1)
    plt.imshow(img)

    plt.subplot(2, 1, 2)
    plt.imshow(new_img)
    plt.show()

    img = cv.imread("huozai.PNG")
    print(img.shape)
    img=cv.cvtColor(img,cv.COLOR_BGR2RGB) #转为RGB格式
    print(img.shape)
    new_img=img_inverse(img)#反色变换
    plt.subplot(2,1,1)
    plt.imshow(img)

    plt.subplot(2,1,2)
    plt.imshow(new_img)
    plt.show()


