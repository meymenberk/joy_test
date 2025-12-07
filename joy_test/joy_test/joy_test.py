#!/usr/bin/env python3
import rclpy
from sensor_msgs.msg import Joy
from rclpy.node import Node
from std_msgs.msg import Int32

class WheelControlIntNode(Node):
    def __init__(self):
        super().__init__('wheel_front_left_controller')
        self.subscription = self.create_subscription(Joy, 'joy', self.joy_callback, 10)
        self.speed_publisher = self.create_publisher(Int32, '/wheel_front_left_speed', 10)
        self.angle_publisher = self.create_publisher(Int32, '/wheel_front_left_angle', 10)
        self.get_logger().info("Tekerlek Kontrolcüsü Başlatıldı...\nBekleniyor...")
        self.axis_speed_index = 1 
        self.axis_angle_index = 0 

    def joy_callback(self, msg):
        raw_speed_float = msg.axes[self.axis_speed_index]
        speed_val = int(raw_speed_float * 63)
        raw_angle_float = msg.axes[self.axis_angle_index]
        angle_val = int(-(raw_angle_float * 90)+ 180)
        
        speed_msg = Int32()
        speed_msg.data = speed_val
        self.speed_publisher.publish(speed_msg)
        
        angle_msg = Int32()
        angle_msg.data = angle_val 
        self.angle_publisher.publish(angle_msg)
        self.get_logger().info(f'Hız: {speed_val} | Açı: {angle_val}')

def main(args=None):
    rclpy.init(args=args)
    node = WheelControlIntNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()