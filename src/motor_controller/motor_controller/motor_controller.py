from typing import cast

import rclpy
from geometry_msgs.msg import Twist, TwistStamped
from rclpy.node import Node


class motor_controller(Node):
    def __init__(self):
        super().__init__('cmd_vel_filter')

        self.get_logger().info('debug started')

        # Ausgang: Typ, Topic, Warteschlangengröße
        self.pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)
        # Eingang: bei jeder Nachricht wird on_cmd aufgerufen
        self.sub = self.create_subscription(
            Twist, '/cmd_vel_key', self.on_cmd, 10)

    def on_cmd(self, msg):
        self.get_logger().info(str(msg))

        out = TwistStamped()
        out.header.stamp = self.get_clock().now().to_msg()
        out.header.frame_id = 'base_link'
        out.twist = msg
        self.pub.publish(out)


def main():
    rclpy.init()
    node = motor_controller()
    try:
        rclpy.spin(node)  # wartet auf Nachrichten, bis Strg+C
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()


if __name__ == '__main__':
    main()
