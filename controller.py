#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist
import math


class WaypointController(Node):

    def __init__(self):
        super().__init__('usv_waypoint_controller')
        self.final_logged = False

        # Robot state
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        # Waypoints (world / odom frame)
        self.waypoints = [
            (1, 2),
            (3, 4),
            (5, 6),
            (10, 8)
        ]
        self.current_wp = 0

        self.goal_tolerance = 0.3  # USV nên để lớn hơn robot mặt đất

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

        self.get_logger().info("USV waypoint controller started")

    def odom_callback(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y

        q = msg.pose.pose.orientation
        siny = 2.0 * (q.w * q.z + q.x * q.y)
        cosy = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
        self.theta = math.atan2(siny, cosy)

    def control_loop(self):

        # ====== DONE ======
        if self.current_wp >= len(self.waypoints):
            self.publish_cmd(0.0, 0.0)

            if not self.final_logged:
                self.get_logger().info("Reached final waypoint. STOP.")
                self.final_logged = True

            return


        goal_x, goal_y = self.waypoints[self.current_wp]

        dx = goal_x - self.x
        dy = goal_y - self.y
        dist = math.sqrt(dx*dx + dy*dy)

        # ====== REACHED WAYPOINT ======
        if dist < self.goal_tolerance:
            self.get_logger().info(
                f"Reached waypoint {self.current_wp}: ({goal_x}, {goal_y})"
            )
            self.current_wp += 1
            self.publish_cmd(0.0, 0.0)
            return

        # ====== CONTROL LAW ======
        desired_theta = math.atan2(dy, dx)
        error_theta = self.normalize_angle(desired_theta - self.theta)

        v = min(1.0, 0.8 * dist)     # USV nên hạn chế tốc độ
        w = 1.5 * error_theta

        self.publish_cmd(v, w)

    def publish_cmd(self, v, w):
        msg = Twist()
        msg.linear.x = v
        msg.angular.z = w
        self.pub.publish(msg)

    @staticmethod
    def normalize_angle(angle):
        while angle > math.pi:
            angle -= 2 * math.pi
        while angle < -math.pi:
            angle += 2 * math.pi
        return angle


def main():
    rclpy.init()
    node = WaypointController()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
