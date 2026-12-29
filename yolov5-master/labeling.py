import os


def check_and_fix_yolo_labels(directory):
    """
    检查和修复YOLO标签文件：
    1. 检查是否有格式错误或`nan`值。
    2. 将类别`1`修改为`0`。

    Args:
        directory (str): 包含YOLO标签文件的目录路径。
    """
    total_files = 0
    error_files = 0
    fixed_files = 0
    error_details = []

    print("=== YOLO 标签检查与修复开始 ===")

    for filename in os.listdir(directory):
        if filename.endswith(".txt"):
            file_path = os.path.join(directory, filename)
            total_files += 1
            file_has_error = False
            file_fixed = False

            try:
                with open(file_path, 'r') as file:
                    lines = file.readlines()

                fixed_lines = []
                for i, line in enumerate(lines, start=1):
                    parts = line.strip().split()

                    # 检查行格式
                    if len(parts) != 5 or not parts[0].isdigit() or any(
                            x == 'nan' or not is_float(x) for x in parts[1:]):
                        file_has_error = True
                        error_details.append((filename, i, line.strip()))
                        print(f"[错误] 文件 {filename}, 行 {i}: {line.strip()}")

                    # 修复类别1为类别0
                    if len(parts) == 5 and parts[0] == '1':
                        parts[0] = '0'
                        file_fixed = True

                    fixed_lines.append(' '.join(parts))

                # 如果文件被修复，写回
                if file_fixed:
                    with open(file_path, 'w') as file:
                        file.write('\n'.join(fixed_lines) + '\n')
                    fixed_files += 1

            except Exception as e:
                print(f"[读取错误] 无法读取文件 {filename}: {e}")
                file_has_error = True

            if file_has_error:
                error_files += 1

    print("\n=== 检查与修复完成 ===")
    print(f"总文件数: {total_files}")
    print(f"存在错误的文件数: {error_files}")
    print(f"被修复的文件数: {fixed_files}")
    if error_details:
        print("\n错误详情:")
        for detail in error_details:
            print(f"文件: {detail[0]}, 行号: {detail[1]}, 内容: {detail[2]}")
    else:
        print("所有文件均正常。")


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
if __name__ == "__main__":
    print("请输入YOLO标签目录路径：")
    directory = input("路径: ").strip()  # 从用户输入获取目录路径
    if os.path.exists(directory):
        check_and_fix_yolo_labels(directory)
    else:
        print("[错误] 输入的路径不存在，请检查后重新运行。")
