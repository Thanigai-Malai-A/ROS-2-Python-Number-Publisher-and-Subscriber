import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class NumberSubscriber(Node):

    def __init__(self):
        super().__init__('number_subscriber')

        self.subscription = self.create_subscription(
            String,
            'numbers',
            self.callback,
            10
        )

    def callback(self, msg):
        first, second = msg.data.split(",")

        first = int(first)
        second = int(second)

        total = first + second

        self.get_logger().info(
            f"Received: {first} + {second} = {total}"
        )


def main(args=None):
    rclpy.init(args=args)

    node = NumberSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()