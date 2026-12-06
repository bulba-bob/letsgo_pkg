#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')
        self.publisher_ = self.create_publisher(Int32, '/even_numbers', 10)
        self.overflow_publisher_ = self.create_publisher(Int32, '/overflow', 10)
        self.timer = self.create_timer(0.1, self.timer_callback) # 10 Гц = 0.1 сек
        self.current_number = 0

    def timer_callback(self):
        if self.current_number >= 100:
            # Публикуем переполнение
            overflow_msg = Int32()
            overflow_msg.data = self.current_number
            self.overflow_publisher_.publish(overflow_msg)
            self.get_logger().warn(f'Переполнение! Отправлено: {self.current_number}')
            self.current_number = 0 # Сбрасываем счетчик

        # Публикуем четное число
        msg = Int32()
        msg.data = self.current_number
        self.publisher_.publish(msg)
        self.get_logger().info(f'Публикую: {self.current_number}')
        
        self.current_number += 2 # Следующее четное

def main(args=None):
    rclpy.init(args=args)
    node = EvenNumberPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
