"""

import os
import xml.etree.ElementTree as ET

# 设置数据集路径和YOLOv5格式的标注文件保存路径
data_dir = './Datasets/datasets/circle/labels'
output_dir = './Datasets/datasets/circle/yolo_labels'

# 创建输出目录
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 遍历数据集文件夹
for xml_file in os.listdir(data_dir):
    if xml_file.endswith('.xml'):
        # 解析XML文件
        tree = ET.parse(os.path.join(data_dir, xml_file))
        root = tree.getroot()

        # 提取图像宽度和高度
        width = int(root.find('size/width').text)
        height = int(root.find('size/height').text)

        # 创建YOLOv5格式的TXT文件
        txt_file = os.path.splitext(xml_file)[0] + '.txt'
        with open(os.path.join(output_dir, txt_file), 'w') as txt:
            for obj in root.findall('object'):
                class_name = obj.find('name').text
                x_min = int(obj.find('bndbox/xmin').text)
                y_min = int(obj.find('bndbox/ymin').text)
                x_max = int(obj.find('bndbox/xmax').text)
                y_max = int(obj.find('bndbox/ymax').text)

                # 计算中心点和归一化坐标
                x_center = (x_min + x_max) / (2 * width)
                y_center = (y_min + y_max) / (2 * height)
                width_norm = (x_max - x_min) / width
                height_norm = (y_max - y_min) / height

                # 将信息写入TXT文件
                txt.write(f'{class_name} {x_center} {y_center} {width_norm} {height_norm}\n')

print("已将XML数据集转换为YOLOv5格式的TXT文件。")

"""


import os
import xml.etree.ElementTree as ET

# 设置数据集路径和YOLOv5格式的标注文件保存路径
data_dir = './Datasets/datasets/circle/labels'
output_dir = './Datasets/datasets/circle/yolo_labels'

# 创建输出目录
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 创建一个字典来存储类别和索引
classes = {}

# 遍历数据集文件夹
for xml_file in os.listdir(data_dir):
    if xml_file.endswith('.xml'):
        # 解析XML文件
        tree = ET.parse(os.path.join(data_dir, xml_file))
        root = tree.getroot()

        # 提取图像宽度和高度
        width = int(root.find('size/width').text)
        height = int(root.find('size/height').text)

        # 创建YOLOv5格式的TXT文件
        txt_file = os.path.splitext(xml_file)[0] + '.txt'
        with open(os.path.join(output_dir, txt_file), 'w') as txt:
            for obj in root.findall('object'):
                class_name = obj.find('name').text
                
                # 如果类别不在字典中，则添加
                if class_name not in classes:
                    classes[class_name] = len(classes)
                
                x_min = int(obj.find('bndbox/xmin').text)
                y_min = int(obj.find('bndbox/ymin').text)
                x_max = int(obj.find('bndbox/xmax').text)
                y_max = int(obj.find('bndbox/ymax').text)

                # 计算中心点和归一化坐标
                x_center = (x_min + x_max) / (2 * width)
                y_center = (y_min + y_max) / (2 * height)
                width_norm = (x_max - x_min) / width
                height_norm = (y_max - y_min) / height

                # 将信息写入TXT文件
                txt.write(f'{classes[class_name]} {x_center} {y_center} {width_norm} {height_norm}\n')

# 生成并保存class.txt
class_file = os.path.join(output_dir, "class.txt")
with open(class_file, 'w') as f:
    for class_name, class_id in classes.items():
        f.write(f'{class_id} {class_name}\n')

print("已将XML数据集转换为YOLOv5格式的TXT文件，并输出了class.txt文件。")
