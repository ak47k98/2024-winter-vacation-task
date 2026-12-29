#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import xml.etree.ElementTree as ET

# 定义类别列表，确保与数据集中 XML 文件的 <name> 标签内容一致
classes = ["Person"]  # 根据实际类别更新此列表

# 坐标转换函数
def convert(size, box):
    dw = 1. / size[0]
    dh = 1. / size[1]
    x = (box[0] + box[1]) / 2.0  # (x_min + x_max) / 2.0
    y = (box[2] + box[3]) / 2.0  # (y_min + y_max)
    w = box[1] - box[0]          # x_max - x_min
    h = box[3] - box[2]          # y_max - y_min
    x = x * dw
    w = w * dw
    y = y * dh
    h = h * dh
    return (x, y, w, h)

# 转换单个 XML 文件的标注
def convert_annotation(image_id, input_dir, output_dir):
    input_path = os.path.join(input_dir, f"{image_id}.xml")
    output_path = os.path.join(output_dir, f"{image_id}.txt")

    with open(input_path, encoding='UTF-8') as in_file:
        tree = ET.parse(in_file)
        root = tree.getroot()
        size = root.find('size')
        w = int(size.find('width').text)
        h = int(size.find('height').text)

        with open(output_path, 'w') as out_file:
            for obj in root.iter('object'):
                cls = obj.find('name').text
                if cls not in classes:
                    print(f"Skipping object with class '{cls}' in {image_id}.xml")
                    continue
                cls_id = classes.index(cls)
                xmlbox = obj.find('bndbox')
                b = (float(xmlbox.find('xmin').text), float(xmlbox.find('xmax').text),
                     float(xmlbox.find('ymin').text), float(xmlbox.find('ymax').text))
                bb = convert((w, h), b)
                out_file.write(f"{cls_id} {' '.join(map(str, bb))}\n")
            print(f"Processed {image_id}.xml, output saved to {output_path}")

# 主函数
if __name__ == "__main__":
    # 输入文件夹的绝对路径
    input_dirs = [
        "./HIT-UAV-Infrared-Thermal-Dataset-main/normal_xml/Annotations",
        "./HIT-UAV-Infrared-Thermal-Dataset-main/rotate_xml/Annotations"
    ]
    output_dir = "./HIT-UAV-Infrared-Thermal-Dataset-main/yololabes/label_txt"  # 输出 TXT 文件夹名称

    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    # 遍历每个输入文件夹
    for input_dir in input_dirs:
        if not os.path.exists(input_dir):
            print(f"Input directory {input_dir} does not exist. Skipping...")
            continue

        # 遍历 XML 文件并转换
        xml_files = [f for f in os.listdir(input_dir) if f.endswith('.xml')]
        for xml_file in xml_files:
            image_id = os.path.splitext(xml_file)[0]
            print(f"Processing: {image_id} in {input_dir}")
            convert_annotation(image_id, input_dir, output_dir)

    print("Conversion completed!")
