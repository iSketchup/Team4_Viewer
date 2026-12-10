from typing import cast

import rclpy
from geometry_msgs.msg import Twist, TwistStamped
from rclpy.node import Node


class motor_controller(Node):
    def __init__(self):
        super().__init__('cmd_vel_filter')

        # Parameter mit Standardwert
        self.declare_parameter('max_linear', 0.22) # m/s
        self.declare_parameter('max_angular', 2.84) # rad/s

        self.get_logger().info('debug started')

        # Ausgang: Typ, Topic, Warteschlangengröße
        self.pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)
        # Eingang: bei jeder Nachricht wird on_cmd aufgerufen
        self.sub = self.create_subscription(
            Twist, '/cmd_vel_key', self.on_cmd, 10)

        self.get_logger().info(
            f'Limits: linear={self.get_parameter("max_linear").value}, '
            f'angular={self.get_parameter("max_angular").value}'
        )


    def on_cmd(self, msg):

        out = TwistStamped()
        out.header.stamp = self.get_clock().now().to_msg()
        out.header.frame_id = 'base_link'
        max_lin = self.get_parameter('max_linear').value
        max_ang = self.get_parameter('max_angular').value

        # Wert auf den Bereich -max bis +max beschränken
        msg.linear.x = max(-max_lin, min(msg.linear.x, max_lin))
        msg.angular.z = max(-max_ang, min(msg.angular.z, max_ang))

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
