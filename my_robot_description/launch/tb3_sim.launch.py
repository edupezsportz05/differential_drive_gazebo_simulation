import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node


def generate_launch_description():

    # TurtleBot3 Gazebo package (temporary)
    pkg_tb3_gazebo = get_package_share_directory("turtlebot3_gazebo")

    # Launch the TurtleBot3 world and robot
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                pkg_tb3_gazebo,
                "launch",
                "turtlebot3_world.launch.py",
            )
        )
    )

    # Bridge /cmd_vel (temporary fix)
    cmd_vel_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="cmd_vel_bridge_fix",
        arguments=[
            "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
        ],
        output="screen",
    )

    return LaunchDescription([
        gazebo,
        cmd_vel_bridge,
    ])
