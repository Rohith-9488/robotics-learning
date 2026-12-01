import random
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class Sensor(Node):
    def __init__(self):
        super().__init__('fake_sensor')
        self.pub = self.create_publisher(Float32, 'distance', 10)
        self.create_timer(1.0, self.send)

    def send(self):
        msg = Float32()
        msg.data = random.uniform(5.0, 100.0)
        self.pub.publish(msg)
        self.get_logger().info(f'Distance: {msg.data:.1f} cm')

rclpy.init()
rclpy.spin(Sensor())
