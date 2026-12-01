import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class Brain(Node):
    def __init__(self):
        super().__init__('brain')
        self.create_subscription(Float32, 'distance', self.decide, 10)

    def decide(self, msg):
        action = 'STOP' if msg.data < 30 else 'FORWARD'
        self.get_logger().info(f'{msg.data:.1f} cm -> {action}')

rclpy.init()
rclpy.spin(Brain())
