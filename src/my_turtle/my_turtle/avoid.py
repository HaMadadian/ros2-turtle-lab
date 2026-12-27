import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim_msgs.msg import Pose


class Avoid(Node):
    def __init__(self):
        super().__init__('avoid')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)

    def on_pose(self, pose):
        # the point 1.5 units ahead of the turtle
        x = pose.x + 1.5 * math.cos(pose.theta)
        y = pose.y + 1.5 * math.sin(pose.theta)

        msg = Twist()
        if 0.5 < x < 10.5 and 0.5 < y < 10.5:
            msg.linear.x = 2.0    # clear: drive
        else:
            msg.linear.x = 0.5    # wall ahead: slow and turn
            msg.angular.z = 2.0
        self.pub.publish(msg)


def main():
    rclpy.init()
    rclpy.spin(Avoid())