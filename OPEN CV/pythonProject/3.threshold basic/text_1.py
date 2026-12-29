import cv2
import numpy as np
import matplotlib.pyplot as plt

# 读取图像
image_path = '000012.jpg'  # 替换为你的图像路径
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# 检查图像是否成功加载
if image is None:
    print("图像加载失败，请检查路径")
else:
    # 自适应阈值处理
    adaptive_thresh = cv2.adaptiveThreshold(
        image,
        255,  # 最大值
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,  # 自适应算法类型
        cv2.THRESH_BINARY,  # 阈值类型
        11,  # 邻域大小（奇数）
        2    # 常数
    )

    # 高斯阈值处理
    gaussian_blur = cv2.GaussianBlur(image, (5, 5), 0)  # 高斯模糊
    _, gaussian_thresh = cv2.threshold(gaussian_blur, 127, 255, cv2.THRESH_BINARY)

    # 显示结果
    plt.figure(figsize=(12, 6))

    plt.subplot(1, 3, 1)
    plt.title('gray')
    plt.imshow(image, cmap='gray')
    plt.axis('off')

    plt.subplot(1, 3, 2)
    plt.title('Adaptive thresholds')
    plt.imshow(adaptive_thresh, cmap='gray')
    plt.axis('off')

    plt.subplot(1, 3, 3)
    plt.title('Gaussian threshold')
    plt.imshow(gaussian_thresh, cmap='gray')
    plt.axis('off')

    plt.tight_layout()
    plt.show()
