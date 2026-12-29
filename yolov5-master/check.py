import os


def check_yolo_labels(directory):
    """
    检查YOLO标签文件中的标签是否完好。

    Args:
        directory (str): 包含YOLO标签文件的目录路径。

    Returns:
        None
    """
    for filename in os.listdir(directory):
        if filename.endswith(".txt"):
            file_path = os.path.join(directory, filename)
            try:
                with open(file_path, 'r') as file:
                    lines = file.readlines()

                for i, line in enumerate(lines, start=1):
                    parts = line.strip().split()
                    # 检查标签是否有 5 个元素以及是否包含 'nan'
                    if len(parts) != 5 or any(x == 'nan' or not is_float(x) for x in parts[1:]):
                        print(f"Error in file {filename}, line {i}: {line.strip()}")
            except Exception as e:
                print(f"Error reading file {filename}: {e}")


def is_float(value):
    """
    检查字符串是否是浮点数。

    Args:
        value (str): 输入字符串。

    Returns:
        bool: 如果字符串是浮点数，返回True；否则返回False。
    """
    try:
        float(value)
        return True
    except ValueError:
        return False


# 使用示例
directory = "./person/labels/train"  # 替换为实际目录路径
check_yolo_labels(directory)
