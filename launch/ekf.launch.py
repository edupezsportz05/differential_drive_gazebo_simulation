from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=['/home/edupez05/ros2_ws/src/gaz_sim/config/ekf.yaml']
    )

    return LaunchDescription([
        ekf_node
    ])

