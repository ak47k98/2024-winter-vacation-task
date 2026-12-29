
"""

import rclpy  # ROS2 Python接口库
from rclpy.node import Node  # ROS2 节点类
from sensor_msgs.msg import Image  # 图像消息类型
from cv_bridge import CvBridge  # ROS与OpenCV图像转换类
import cv2  # Opencv图像处理库


class ImagePublisher(Node):
    def __init__(self, name):
        super().__init__(name)  # ROS2节点父类初始化
        self.publisher_ = self.create_publisher(Image, '/image_raw', 10)
        #self.publisher_ = self.create_publisher(Image, 'image_raw', 10)  # 创建发布者对象（消息类型、话题名、队列长度）
        self.timer = self.create_timer(0.1, self.timer_callback)  # 创建一个定时器（单位为秒的周期，定时执行的回调函数）
        self.cap = cv2.VideoCapture(0)  # 创建一个视频采集对象，驱动相机采集图像（相机设备号）
        self.cv_bridge = CvBridge()  # 创建一个图像转换对象，用于稍后将OpenCV的图像转换成ROS的图像消息

    def timer_callback(self):
        ret, frame = self.cap.read()  # 一帧一帧读取图像

        if ret:  # 如果图像读取成功
            # 图像大小调整（如果需要）可以在这里进行，示例代码如下：
            # frame = cv2.resize(frame, (640, 480), interpolation=cv2.INTER_LINEAR)

            # 转换OpenCV图像到ROS消息格式并发布
            msg = self.cv_bridge.cv2_to_imgmsg(frame, 'bgr8')
            self.publisher_.publish(msg)
            self.get_logger().info('Publishing video frame')  # 输出日志信息，提示已经完成图像话题发布


def main(args=None):  # ROS2节点主入口main函数
    rclpy.init(args=args)  # ROS2 Python接口初始化
    node = ImagePublisher("topic_webcam_pub")  # 创建ROS2节点对象并进行初始化
    rclpy.spin(node)  # 进入循环等待处理回调函数
    node.destroy_node()  # 销毁节点对象
    rclpy.shutdown()  # 关闭ROS2 Python接口


if __name__ == '__main__':
    main()
"""




"""
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class CameraImagePublisher(Node):
    def __init__(self):
        super().__init__('camera_image_publisher')
        self.publisher_ = self.create_publisher(Image, '/image_raw', 10)
        self.timer_period = 0.1  # 定时器周期设置为0.1秒（10Hz的帧率）
        self.timer = self.create_timer(self.timer_period, self.timer_callback)

        # 使用0号相机设备
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            self.get_logger().error('Could not open video device')
            exit(1)

        self.bridge = CvBridge()

    def timer_callback(self):
        ret, frame = self.cap.read()
        if ret:
            # 如果需要，可以在这里调整图像大小
            # frame = cv2.resize(frame, (640, 480))

            # 将OpenCV的图像格式转换为ROS的图像消息
            msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
            # 发布图像消息
            self.publisher_.publish(msg)
            self.get_logger().info('Publishing camera image')
        else:
            self.get_logger().error('Frame capture failed')

    def __del__(self):
        # 确保在节点销毁时释放相机资源
        self.cap.release()


def main(args=None):
    rclpy.init(args=args)
    camera_image_publisher = CameraImagePublisher()
    try:
        rclpy.spin(camera_image_publisher)
    except KeyboardInterrupt:
        # 处理Ctrl-C中断
        pass
    finally:
        # 清理并关闭节点
        camera_image_publisher.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
"""
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np


class CameraImagePublisher(Node):
    def __init__(self):
        super().__init__('camera_image_publisher')
        self.publisher_ = self.create_publisher(Image, '/image_raw', 10)
        self.timer_period = 0.1
        self.timer = self.create_timer(self.timer_period, self.timer_callback)

        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            self.get_logger().error('Could not open video device')
            exit(1)

        self.bridge = CvBridge()
        self.jpeg_quality = 70  # 初始JPEG质量值

    def timer_callback(self):
        ret, frame = self.cap.read()
        if ret:



            # 压缩图像为JPEG格式
            encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), self.jpeg_quality]
            result, encimg = cv2.imencode('.jpg', frame, encode_param)
            if not result:
                raise RuntimeError('Could not encode image!')

            # 将压缩的图像二进制数据转换为1D Numpy数组
            msg_data = np.array(encimg).tostring()

            # 使用cv_bridge构建Image消息的一部分
            msg_header = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8').header

            # 创建Image消息
            msg = Image(header=msg_header, height=frame.shape[0], width=frame.shape[1],
                        encoding='jpeg', is_bigendian=0, step=len(msg_data), data=msg_data)

            msg.encoding = '8UC1'  # 或使用 'mono8'，这样订阅者节点就不会因为无法识别而出错
            msg.height = 1
            msg.width = len(msg_data)
            msg.step = len(msg_data)
            msg.data = np.array(encimg).tobytes()

            # 发布消息
            self.publisher_.publish(msg)
            self.get_logger().info('Publishing compressed camera image')
        else:
            self.get_logger().error('Frame capture failed')

    # 注意: 在这里未实现动态调整JPEG质量的逻辑
    # 您需要提供一种机制（如ROS参数服务器）来在运行时改变self.jpeg_quality的值

    def __del__(self):
        self.cap.release()


def main(args=None):
    rclpy.init(args=args)
    camera_image_publisher = CameraImagePublisher()
    try:
        rclpy.spin(camera_image_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        camera_image_publisher.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()