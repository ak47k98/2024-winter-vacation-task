import os
import cv2

# 假设从 API 获取到的 live_stream_url
live_stream_url = os.environ["WINTER_STREAM_URL"]

# 使用 OpenCV 打开 RTMP 流
cap = cv2.VideoCapture(live_stream_url)

# 检查视频流是否成功打开
if not cap.isOpened():
    print("无法打开视频流")
    exit()

print("视频流已打开")

# 实时显示视频流
while True:
    ret, frame = cap.read()
    if not ret:
        print("无法读取帧，可能是视频流问题或连接中断")
        break

    # 显示当前帧
    cv2.imshow('Live Stream', frame)

    # 按 'q' 键退出
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 释放资源
cap.release()
cv2.destroyAllWindows()
