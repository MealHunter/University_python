import cv2

# 打开视频文件
cap = cv2.VideoCapture(r'C:\Users\彪\Desktop\实习材料模板\cheliang.mp4')

if not cap.isOpened():
    print("Error: Unable to open video file")
    exit()

# 获取第一帧图像
ret, frame = cap.read()
if not ret:
    print("Error: Unable to read first frame")
    exit()

gray_prev = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

# 设置跟踪框的初始位置
x, y, w, h = 400, 200, 100, 100
track_window = (x, y, w, h)

# 设置追踪器参数
term_crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 1)

while True:
    # 读取下一帧图像
    ret, frame = cap.read()
    if not ret:
        break

    # 转换为灰度图像
    gray_next = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 计算帧差图像
    diff = cv2.absdiff(gray_next, gray_prev)

    # 对帧差图像进行二值化处理
    ret, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)

    # 对二值化图像进行形态学操作，去除噪声
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

    # 进行目标跟踪
    ret, track_window = cv2.CamShift(thresh, track_window, term_crit)

    # 在图像上绘制跟踪结果
    x, y, w, h = track_window
    img_draw = cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.imshow('tracking', img_draw)

    # 更新灰度图像
    gray_prev = gray_next

    # 按下 ESC 键退出循环
    k = cv2.waitKey(60) & 0xff
    if k == 27:
        break

# 释放资源
cap.release()
cv2.destroyAllWindows()
