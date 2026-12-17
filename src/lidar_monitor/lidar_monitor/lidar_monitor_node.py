import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
import math

class LidarMonitor(Node):
    def __init__(self):
        super().__init__('lidar_monitor')

        # Gibt Daten über den Lidar zurück
        self.lidar_subscription = self.create_subscription(LaserScan, '/scan', self.scanner_callback, 10)

        self.timer = self.create_timer(0.05, self.terminal_callback)
        # Gibt Daten über den Odometer zurück (Für die zurückgelegte Distanz)
        self.odometer_subscription = self.create_subscription(Odometry, '/odometry', self.odometry_callback, 10)
        self.prev_x = None
        self.prev_y = None
        self.total_distance = 0.0
        self.valid_hits = 0
        self.valid_distances = []
        self.get_logger().info('---------------------------------------------------------------------')
        self.get_logger().info('Lidar Monitor started...')
        self.get_logger().info('---------------------------------------------------------------------')


    def odometry_callback(self, msg: Odometry):
        curr_x = msg.pose.pose.position.x
        curr_y = msg.pose.pose.position.y
        if self.prev_x is not None and self.prev_y is not None:
            step_distance = math.hypot(curr_x - self.prev_x, curr_y - self.prev_y)
            if step_distance > 1e-4:
                self.total_distance += step_distance
        self.prev_x = curr_x
        self.prev_y = curr_y


    def scanner_callback(self, msg: LaserScan):
        self.ranges = msg.ranges
        # Anzahl an laser die ein Objekt treffen
        for laser in msg.ranges:
            if math.isfinite(laser) and msg.range_min <= laser <= msg.range_max:
                self.valid_hits += 1
                self.valid_distances.append(laser)

    def terminal_callback(self):
        if len(self.valid_distances) != 0:
            self.get_logger().info(
                f'Lidar Monitor received distance: {min(self.valid_distances):.2f}m\n'
                f'Number of Rays hit: {self.valid_hits}\n'
                f'Angle of Ray: {self.angle}\n')
        if self.total_distance != 0.0:
            self.get_logger().info(f'Total distance traveled: {self.total_distance:.2f}m')

        self.valid_distances = []
        self.valid_hits = 0

def main(args=None):
    rclpy.init(args=args)
    node = LidarMonitor()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
