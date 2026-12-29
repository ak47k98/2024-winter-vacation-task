# 2024 视觉寒假任务公开归档

本分支整理了 OpenCV 练习、YOLOv5 训练与推理代码、ROS 2 节点、标注和可公开的实验素材。部分标注来自原项目暂存区和训练数据压缩包。同一路径且内容一致的标注只保留一份。部分图片、视频和大模型未收录，使用数据集前请按文件名核对图片与标注的配对关系。

## 运行准备

- `yolov5-master` 中保留了上游的说明、依赖清单和许可证。请按实际目录检查数据集 YAML 及示例中的相对路径。
- `ros_dev/src/yolov5_ros2` 是基于 [fishros/yolov5_ros2](https://github.com/fishros/yolov5_ros2/tree/282ebf20d2c908eaddd0c874470ece40a2154afc) 的本地版本。这个目录以普通文件保存。构建产物和运行日志需要在本机重新生成。
- 仅在使用对应示例时，才需要在本地设置下列环境变量。请勿将真实值写入版本库。

| 文件 | 环境变量 |
| --- | --- |
| `yolov5-master/trying.py` | `WINTER_API_BASE_URL`、`WINTER_APP_ID`、`WINTER_APP_SECRET`、`WINTER_DEVICE_SN` |
| `yolov5-master/show_1.py` | `WINTER_STREAM_URL` |
| `OPEN CV/pythonProject/13.camera text/13.camera.py` | `WINTER_CAMERA_URL` |

训练和推理前请确认当前脚本需要的权重已放到对应路径。部分示例的本机路径已替换，视频示例可能只保留画面。第三方组件及素材沿用各自的授权条件。
