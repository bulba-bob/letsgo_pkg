#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')
        
        # 1. ОБЪЯВЛЯЕМ ПАРАМЕТРЫ (обязательно до их использования!)
        self.declare_parameter('publish_frequency', 10.0) # по умолчанию 10 Гц
        self.declare_parameter('overflow_threshold', 100) # по умолчанию 100
        self.declare_parameter('topic_name', '/even_numbers') # по умолчанию /even_numbers

        # 2. ЧИТАЕМ ПАРАМЕТРЫ
        freq = self.get_parameter('publish_frequency').value
        self.threshold = self.get_parameter('overflow_threshold').value
        topic = self.get_parameter('topic_name').value

        # 3. ПРИМЕНЯЕМ ИХ
        self.publisher_ = self.create_publisher(Int32, topic, 10)
        self.overflow_publisher_ = self.create_publisher(Int32, '/overflow', 10)
        
        # Время таймера = 1.0 / частота (например, для 10 Гц это 0.1 сек)
        timer_period = 1.0 / freq 
        self.timer = self.create_timer(timer_period, self.timer_callback)
        
        self.current_number = 0
        self.get_logger().info(f'Запущено с частотой {freq} Гц, порог {self.threshold}, топик {topic}')

    def timer_callback(self):
        if self.current_number >= self.threshold:
            overflow_msg = Int32()
            overflow_msg.data = self.current_number
            self.overflow_publisher_.publish(overflow_msg)
            self.get_logger().warn(f'Переполнение! Отправлено: {self.current_number}')
            self.current_number = 0

        msg = Int32()
        msg.data = self.current_number
        self.publisher_.publish(msg)
        self.get_logger().info(f'Публикую: {self.current_number}')
        self.current_number += 2

def main(args=None):
    rclpy.init(args=args)
    node = EvenNumberPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
