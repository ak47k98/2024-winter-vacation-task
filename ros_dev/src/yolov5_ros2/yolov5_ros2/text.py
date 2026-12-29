#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
使用YOLOv5进行对象检测的ROS 2节点。
"""

import os
import rclpy
from rclpy.node import Node
from ament_index_python.packages import get_package_share_directory
from cv_bridge import CvBridge
from sensor_msgs.msg import Image
from yolov5 import YOLOv5  # YOLOv5用于对象检测的库


# 创建一个与YOLOv5接口的ROS 2节点子类。
class YoloV5Ros2(Node):
    def __init__(self):
        super().__init__('yolov5_ros2')  # 用名为 'yolov5_ros2' 初始化节点

        # 初始化模型和ROS 2参数。
        package_share_directory = get_package_share_directory('yolov5_ros2')  # 获取用于配置文件的包目录
        model_name = self.declare_parameter('model', 'yolov5s').value  # 模型名称，例如 'yolov5s'
        device = self.declare_parameter('device', 'cpu').value  # 计算设备：'cpu' 或 'cuda'

        # 加载YOLOv5模型
        model_path = os.path.join(package_share_directory, 'config', f'{model_name}.pt')
        self.yolov5 = YOLOv5(model_path=model_path, device=device)
        self.get_logger().info(f'YOLOv5模型从以下路径加载： {model_path}')

        # 创建图像订阅者
        image_topic = self.declare_parameter('image_topic', '/image_raw').value
        self.image_sub = self.create_subscription(Image, image_topic, self.image_callback, 10)
        self.get_logger().info(f'订阅到： {image_topic}')

        # 创建CvBridge实例进行图像转换
        self.bridge = CvBridge()

        # 设置标志位以启用/禁用可视化和结果发布
        self.show_result = self.declare_parameter('show_result', False).value
        self.pub_result_img = self.declare_parameter('pub_result_img', False).value

    def image_callback(self, msg: Image):
        # 处理即将到来的图像的回调函数
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')  # 将ROS图像消息转换为OpenCV图像格式
        except Exception as e:
            self.get_logger().error('转换图像失败：' + str(e))
            return

        # 在图像上运行模型预测
        results = self.yolov5.predict(cv_image)
        detections = results.pred[0]  # 检测的结果

        # 记录检测到的对象
        for i, det in enumerate(detections):
            # 每个检测的格式: x1, y1, x2, y2, confidence, class
            x1, y1, x2, y2, conf, cls = det.tolist()
            class_name = results.names[int(cls)]
            self.get_logger().info(f'检测到 {class_name}，置信度 {conf:.3f}')

            # 若需要则在图像上绘制边界框
            if self.show_result or self.pub_result_img:
                cv2.rectangle(cv_image, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                cv2.putText(cv_image, f'{class_name} {conf:.3f}', (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX,
                            0.5, (0, 255, 0), 2)

        # 若需要则显示带有检测结果的图像
        if self.show_result:
            cv2.imshow('YOLOv5检测结果', cv_image)
            cv2.waitKey(1)

        # 若需要则发布含有检测结果的图像
        if self.pub_result_img:
            try:
                result_img_msg = self.bridge.cv2_to_imgmsg(cv_image, encoding='bgr8')  # 将OpenCV图像转换为ROS图像消息
                result_img_msg.header = msg.header  # 使用输入图像相同的头信息
                self.result_img_pub.publish(result_img_msg)  # 发布结果图像
            except Exception as e:
                self.get_logger().error('转换并发布图像失败：' + str(e))


# 节点的主入口点
def main(args=None):
    rclpy.init(args=args)  # 初始化与ROS的通信
    node = YoloV5Ros2()  # 创建YOLOv5Ros2节点实例
    try:
        rclpy.spin(node)  # 保持节点运行
    except KeyboardInterrupt:
        pass  # 允许在Ctrl+C时优雅退出
    finally:
        node.destroy_node()  # 清理节点
        rclpy.shutdown()  # 关闭ROS通信


if __name__ == '__main__':
    main()