import cv2

#读取视频
# video=cv2.VideoCapture("")

video=cv2.VideoCapture(0)#读取摄像头
fps=video.get(cv2.CAP_PROP_FPS)#读取视频帧速率
#print(fps)

#显示视频
while True:
    # 其中ret是bool类型，如果读取帧是正确的返回True，读取到最后返回False
    ret,frame=video.read()#以帧的方式读取视频
    if ret==False:
        break
    img=cv2.resize(frame,(1920,1080))
    cv2.nameWindow("myframe",0)
    cv2.imshow("myframe",img)
    cv2.waitKey(int(60/fps))

cv2.destroyAllWindows()