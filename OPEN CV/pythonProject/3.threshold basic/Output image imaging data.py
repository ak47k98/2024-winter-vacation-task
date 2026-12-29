"""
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
    gray = cv2.imread("000012.jpg", cv2.IMREAD_GRAYSCALE)
    """"""
    binary_adaptive = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 155, 1)
    # 自适应阈值算法


    ret1, binary_otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # 大金算法



    # 计算直方图
    hist = cv2.calcHist([image], [0], None, [256], [0, 256])

    # 绘制直方图
    plt.figure(figsize=(10, 5))
    plt.plot(hist, color='black')
    plt.title('Image grayscale histogram')
    plt.xlabel('Grayscale values')
    plt.ylabel('Pixel count')
    plt.xlim([0, 256])
    plt.grid()

    # 显示图像和直方图
    plt.tight_layout()
    plt.show()
"""
import cv2
import numpy as np
import matplotlib.pyplot as plt


def draw_histogram(image):
    """绘制图像的灰度直方图"""
    hist = cv2.calcHist([image], [0], None, [256], [0, 256])

    plt.figure(figsize=(10, 5))
    plt.plot(hist, color='black')
    plt.title('Image Grayscale Histogram')
    plt.xlabel('Grayscale Values')
    plt.ylabel('Pixel Count')
    plt.xlim([0, 256])
    plt.grid()
    plt.tight_layout()
    plt.show()


# 读取图像
image_path = '000012.jpg'  # 替换为你的图像路径
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# 检查图像是否成功加载
if image is None:
    print("图像加载失败，请检查路径")
else:
    gray = cv2.imread("000012.jpg", cv2.IMREAD_GRAYSCALE)
    # 自适应阈值算法
    binary_adaptive = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 155, 1)

    # Otsu算法
    ret1, binary_otsu = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    avevalue = 158


    avevalue, result0 = cv2.threshold(gray, avevalue, 255, cv2.THRESH_BINARY)
    # 绘制直方图
    #draw_histogram(image)

    # 如果需要，可以绘制二值图像的直方图
    #draw_histogram(binary_adaptive)
    #draw_histogram(binary_otsu)
    draw_histogram(result0)


