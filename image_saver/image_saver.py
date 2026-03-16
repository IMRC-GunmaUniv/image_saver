#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
import cv2
from cv_bridge import CvBridge
import os


class ImageSaver(Node):

    def __init__(self):
        super().__init__('image_saver')

        self.bridge = CvBridge()
        self.image_save_dir = os.path.join(os.path.expanduser('~'), 'ball_ws', 'images')
        os.makedirs(self.image_save_dir, exist_ok=True)
        self.image_counter = 0

        self.create_subscription(Image, 'ball_detector/raw_image', self.raw_image_cb, 10)

        self.get_logger().info(f'画像保存先: {self.image_save_dir}')

    def raw_image_cb(self, msg: Image):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            filename = os.path.join(self.image_save_dir, f'{self.image_counter:06d}.jpg')
            cv2.imwrite(filename, cv_image)
            self.image_counter += 1
            self.get_logger().info(f'保存: {filename}')
        except Exception as e:
            self.get_logger().error(f'画像保存エラー: {e}')


def main():
    rclpy.init()
    node = ImageSaver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()