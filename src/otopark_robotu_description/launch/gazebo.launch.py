import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, ExecuteProcess
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_name = 'otopark_robotu_description'
    pkg_share = get_package_share_directory(pkg_name)

    # Paths to files
    world_file = os.path.join(pkg_share, 'worlds', 'parking_lot.world')
    xacro_file = os.path.join(pkg_share, 'urdf', 'otopark_robotu.xacro')
    
    # Launch configurations
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    world = LaunchConfiguration('world', default=world_file)
    
    # Declare launch arguments
    declare_world_cmd = DeclareLaunchArgument(
        'world',
        default_value=world_file,
        description='Full path to world model file to load')
        
    # Start Gazebo server
    start_gazebo_server_cmd = ExecuteProcess(
        cmd=['gzserver', '--verbose', '-s', 'libgazebo_ros_init.so', '-s', 'libgazebo_ros_factory.so', world],
        cwd=[pkg_share],
        output='screen')
        
    # Start Gazebo client
    start_gazebo_client_cmd = ExecuteProcess(
        cmd=['gzclient'],
        cwd=[pkg_share],
        output='screen')
        
    # Robot state publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'robot_description': open(xacro_file, 'r').read()
        }])
        
    # Spawn robot in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'otopark_robotu', '-topic', 'robot_description', '-x', '0', '-y', '0', '-z', '0.1'],
        output='screen')
        
    # Joint state publisher
    joint_state_publisher = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time
        }])
        
    # RViz
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', os.path.join(pkg_share, 'rviz', 'urdf.rviz')],
        parameters=[{
            'use_sim_time': use_sim_time
        }])
        
    # Diagnostics aggregator
    diagnostics_aggregator = Node(
        package='diagnostic_aggregator',
        executable='aggregator_node',
        name='diagnostic_aggregator',
        output='screen')

    # Create the launch description and populate
    ld = LaunchDescription()
    
    # Add declarations
    ld.add_action(declare_world_cmd)
    
    # Add nodes
    ld.add_action(start_gazebo_server_cmd)
    ld.add_action(start_gazebo_client_cmd)
    ld.add_action(robot_state_publisher)
    ld.add_action(spawn_entity)
    ld.add_action(joint_state_publisher)
    ld.add_action(rviz)
    ld.add_action(diagnostics_aggregator)
    
    return ld