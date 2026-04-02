#!/usr/bin/env python3

import os
from launch.actions import TimerAction
from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node


def generate_launch_description():

    # --------------------
    # Package paths
    # --------------------
    pkg_gaz_sim = get_package_share_directory('gaz_sim')
    ros_gz_sim = get_package_share_directory('ros_gz_sim')

    # --------------------
    # World & robot files
    # --------------------
    world_file = os.path.join(pkg_gaz_sim, 'world', 'world.sdf')

    # URDF → TF only
    robot_urdf = os.path.join(pkg_gaz_sim, 'urdf', 'bot.urdf')

    # SDF → Gazebo physics + systems
    robot_sdf = os.path.join(pkg_gaz_sim, 'urdf', 'bot.sdf')

    # --------------------
    # Gazebo (server + GUI)
    # --------------------
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(ros_gz_sim, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={
            'gz_args': ['-r -v2 ', world_file],
            'on_exit_shutdown': 'true'
        }.items()
    )

    # --------------------
    # Robot State Publisher (TF)
    # --------------------
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[
            {'use_sim_time': True},
            {'robot_description': open(robot_urdf).read()}
        ]
    )

    # --------------------
    # Joint State Publisher (REQUIRED for TF)
    # --------------------
    joint_state_publisher = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        output='screen',
        parameters=[
            {'use_sim_time': True},
            {'robot_description': open(robot_urdf).read()}
        ]
    )

    # --------------------
    # Spawn robot into Gazebo (SDF!)
    # --------------------
    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-name', 'my_bot',
            '-file', robot_sdf,
            '-x', '1.2',
            '-y', '-2.2',
            '-z', '0.1',
            '-Y', '0.0'
        ],
        output='screen'
    )

    # --------------------
    # ROS ↔ Gazebo bridge
    # --------------------
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU',
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            
            # Bridge odometry - THIS IS KEY
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            
            # Bridge TF - THIS IS KEY  
            #'/model/my_bot/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
            
            '/model/my_bot/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model',
        ],
        remappings=[
            ('/odom', '/odom'),
            #('/model/my_bot/tf', '/tf'),
            ('/model/my_bot/joint_states', '/joint_states'),
        ],
        parameters=[{'use_sim_time': True}],
        output='screen',
    )

    # --------------------
    # Launch description
    # --------------------
    ld = LaunchDescription()

    ld.add_action(gazebo)
    ld.add_action(robot_state_publisher)
    ld.add_action(joint_state_publisher)
    ld.add_action(spawn_robot)

    # ⬇️ Correct delayed bridge startup (FIXED)
    ld.add_action(TimerAction(
        period=2.0,
        actions=[bridge]
    ))

    return ld
