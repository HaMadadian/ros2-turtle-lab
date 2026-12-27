import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim_msgs.msg import Pose
from std_srvs.srv import SetBool


class Avoid(Node):
    def __init__(self):
        super().__init__('avoid')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.declare_parameter('speed', 2.0)
        self.declare_parameter('turn_rate', 2.0)
        self.paused = False
        self.create_service(SetBool, 'pause', self.on_pause)

    def on_pose(self, pose):
        if self.paused:
            self.pub.publish(Twist())    # all zeros: stop
            return
        
        # the point 1.5 units ahead of the turtle
        x = pose.x + 1.5 * math.cos(pose.theta)
        y = pose.y + 1.5 * math.sin(pose.theta)

        msg = Twist()
        speed = self.get_parameter('speed').value
        turn_rate = self.get_parameter('turn_rate').value

        if 0.5 < x < 10.5 and 0.5 < y < 10.5:
            msg.linear.x = speed
        else:
            msg.linear.x = 0.5
            msg.angular.z = turn_rate

        self.pub.publish(msg)

    def on_pause(self, request, response):
        self.paused = request.data    # True or False from the caller
        response.success = True
        response.message = 'paused' if self.paused else 'running'
        return response

def main():
    rclpy.init()
    rclpy.spin(Avoid())