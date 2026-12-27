from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
        ),
        Node(
            package='my_turtle',
            executable='avoid',
            parameters=[{'speed': 3.0, 'turn_rate': 3.0}],
            output='screen',
        ),
    ])