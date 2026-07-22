import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class NumberPublisher(Node):

    def __init__(self):
        super().__init__('number_publisher')

        self.publisher_ = self.create_publisher(String, 'numbers', 10)

    def publish_numbers(self):
        first = input("Enter first number: ")
        second = input("Enter second number: ")

        msg = String()
        msg.data = first + "," + second

        self.publisher_.publish(msg)

        self.get_logger().info(f'Published: {first}, {second}')


def main(args=None):
    rclpy.init(args=args)

    node = NumberPublisher()

    try:
        while rclpy.ok():
            node.publish_numbers()

    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()