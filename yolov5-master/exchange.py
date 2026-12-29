
"""

import os

def convert_uav123_to_yolo(xmin, ymin, width, height, img_width, img_height, class_id=0):
    """
    #将UAV123标签转换为YOLOv5格式
    #xmin, ymin: 左上角坐标
    #width, height: 边界框的宽高
    #img_width: 图像宽度
    #img_height: 图像高度
    #class_id: 类别索引，默认为0
    """
    # 计算中心点坐标并归一化
    x_center = (xmin + width / 2) / img_width
    y_center = (ymin + height / 2) / img_height
    norm_width = width / img_width
    norm_height = height / img_height

    return f"{class_id} {x_center:.6f} {y_center:.6f} {norm_width:.6f} {norm_height:.6f}"

def process_uav123_sequence(sequence_name, sequence_label_file, sequence_image_dir, sequence_output_dir):
    """
    #处理一个视频序列的UAV123标签并生成YOLOv5标签文件
    #sequence_name: 视频序列名称
    #sequence_label_file: 对应的UAV123标注文件路径
    #sequence_image_dir: 图像序列的目录
    #sequence_output_dir: YOLO格式标签保存的目录
    """
    # 确保输出目录存在
    if not os.path.exists(sequence_output_dir):
        os.makedirs(sequence_output_dir)

    # 读取标注文件
    with open(sequence_label_file, 'r') as f:
        labels = f.readlines()

    # 对每一帧进行处理
    for idx, label in enumerate(labels):
        label = label.strip()
        if label in ['0', '0 0 0 0']:
            # 无目标，跳过
            continue

        # UAV123格式: xmin, ymin, width, height
        xmin, ymin, width, height = map(float, label.strip().split(','))

        # 读取当前帧图像的宽高
        image_path = os.path.join(sequence_image_dir, f"{idx+1:06d}.jpg")
        if not os.path.exists(image_path):
            print(f"Warning: Image '{image_path}' not found. Skipping frame {idx+1}.")
            continue  # 如果图像不存在，跳过该帧

        from PIL import Image
        with Image.open(image_path) as img:
            img_width, img_height = img.size

        # 转换为YOLO格式
        yolo_label = convert_uav123_to_yolo(xmin, ymin, width, height, img_width, img_height)

        # 保存为YOLO格式的标签文件
        label_output_path = os.path.join(sequence_output_dir, f"{idx+1:06d}.txt")
        with open(label_output_path, 'w') as f:
            f.write(yolo_label)

def process_uav123_dataset(uav123_label_dir, uav123_image_dir, output_dir):
    """
    #处理整个UAV123数据集，将标签转换为YOLOv5格式
    #uav123_label_dir: UAV123标注文件的根目录
    #uav123_image_dir: UAV123图像序列的根目录
    #output_dir: YOLO格式标签保存的根目录
    """
    # 遍历每个视频序列的标签
    for label_file in os.listdir(uav123_label_dir):
        if not label_file.endswith('.txt'):
            continue  # 跳过非文本文件

        sequence_name = os.path.splitext(label_file)[0]
        sequence_label_file = os.path.join(uav123_label_dir, label_file)
        sequence_image_dir = os.path.join(uav123_image_dir, sequence_name)
        sequence_output_dir = os.path.join(output_dir, sequence_name)

        if os.path.exists(sequence_label_file) and os.path.exists(sequence_image_dir):
            print(f"Processing sequence '{sequence_name}'...")
            process_uav123_sequence(sequence_name, sequence_label_file, sequence_image_dir, sequence_output_dir)
        else:
            print(f"Warning: Sequence '{sequence_name}' is missing label or image directory. Skipping.")

# 示例调用
if __name__ == "__main__":
    uav123_label_dir = './Dataset_UAV123/UAV123/anno/UAV123'  # UAV123标注文件所在目录
    uav123_image_dir = './Dataset_UAV123/UAV123/data_seq/UAV123'  # 图像序列目录
    output_dir = './Dataset_UAV123/UAV123/yolo_labels'  # YOLO格式标签保存的目录

    # 开始转换
    process_uav123_dataset(uav123_label_dir, uav123_image_dir, output_dir)
    """
