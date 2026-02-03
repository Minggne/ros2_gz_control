#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist
import math


class SimpleController(Node):

    def __init__(self):
        super().__init__('simple_controller')

        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        self.goal_x = -2
        self.goal_y = 1

        self.sub = self.create_subscription(
            Odometry,
            '/odom',
            self.odom_callback,
            10
        )

        self.pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.timer = self.create_timer(0.1, self.control_loop)

        self.get_logger().info("Simple controller started")

    def odom_callback(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y

        q = msg.pose.pose.orientation
        siny = 2.0 * (q.w * q.z + q.x * q.y)
        cosy = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
        self.theta = math.atan2(siny, cosy)

    def control_loop(self):
        dx = self.goal_x - self.x
        dy = self.goal_y - self.y
        dist = math.sqrt(dx*dx + dy*dy)

        if dist < 0.1:
            self.publish_cmd(0.0, 0.0)
            return

        desired_theta = math.atan2(dy, dx)
        error_theta = desired_theta - self.theta

        v = 0.5 * dist
        w = 1.5 * error_theta

        self.publish_cmd(v, w)

    def publish_cmd(self, v, w):
        msg = Twist()
        msg.linear.x = v
        msg.angular.z = w
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = SimpleController()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
