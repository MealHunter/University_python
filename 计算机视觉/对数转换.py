#图像处理：对数转换：
# 因为我们在对图像进行运算时，其值会超出255，为显示图像要转换为0-255之间的值
import matplotlib.pyplot as plt
import numpy as np

def img_log(input):
    output= np.log(1+input)
    return output

if __name__ == "__main__":
    img = np.array([[0, 50], [250, 25500]])
    new_img = img_log(img)

    plt.subplot(2, 1, 1)
    plt.imshow(img)
    
    plt.subplot(2, 1, 2)
    plt.imshow(new_img)

    plt.show()
