#!/usr/bin/env python3
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    pkg_cartographer_config = get_package_share_directory('cartographer_config')
    
    # Cartographer Node
    cartographer_node = Node(
        package='cartographer_ros',
        executable='cartographer_node',
        name='cartographer_node',
        output='screen',
        parameters=[{'use_sim_time': True}],
        arguments=[
            '-configuration_directory', os.path.join(pkg_cartographer_config, 'config'),
            '-configuration_basename', 'my_robot.lua'
        ],
        remappings=[
            ('scan', '/scan'),           # Map to your LIDAR topic
            ('imu', '/imu'),             # Map to your IMU topic
            ('odom', '/odom'),           # Map to your odometry topic
        ]
    )
    
    # Cartographer Occupancy Grid Node
    occupancy_grid_node = Node(
        package='cartographer_ros',
        executable='cartographer_occupancy_grid_node',
        name='occupancy_grid_node',
        output='screen',
        parameters=[{'use_sim_time': True}],
        arguments=['-resolution', '0.05']  # 5cm grid resolution
    )
    
    # RViz2
    rviz_config_dir = os.path.join(pkg_cartographer_config, 'rviz', 'cartographer.rviz')
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        parameters=[{'use_sim_time': True}],
        arguments=['-d', rviz_config_dir]
    )
    
    return LaunchDescription([
        cartographer_node,
        occupancy_grid_node,
        rviz_node
    ])