import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_name = 'otopark_robotu_description'
    pkg_share = get_package_share_directory(pkg_name)

    # Paths to configuration files
    nav2_params = os.path.join(pkg_share, 'config', 'nav2_params.yaml')
    map_file = os.path.join(pkg_share, 'maps', 'parking_lot.yaml')
    rviz_config = os.path.join(pkg_share, 'rviz', 'navigation.rviz')

    # Declare launch arguments
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    map = LaunchConfiguration('map', default=map_file)

    # Map server
    map_server = Node(
        package='nav2_map_server',
        executable='map_server',
        name='map_server',
        output='screen',
        parameters=[{'yaml_filename': map}],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # AMCL (Adaptive Monte Carlo Localization)
    amcl = Node(
        package='nav2_amcl',
        executable='amcl',
        name='amcl',
        output='screen',
        parameters=[nav2_params],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # Lifecycle manager
    lifecycle_manager = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_localization',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time},
                    {'autostart': True},
                    {'node_names': ['map_server', 'amcl']}]
    )

    # Planner server
    planner = Node(
        package='nav2_planner',
        executable='planner_server',
        name='planner_server',
        output='screen',
        parameters=[nav2_params],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # Controller server
    controller = Node(
        package='nav2_controller',
        executable='controller_server',
        name='controller_server',
        output='screen',
        parameters=[nav2_params],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # Recoveries server
    recoveries = Node(
        package='nav2_recoveries',
        executable='recoveries_server',
        name='recoveries_server',
        output='screen',
        parameters=[nav2_params],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # BT navigator
    bt_navigator = Node(
        package='nav2_bt_navigator',
        executable='bt_navigator',
        name='bt_navigator',
        output='screen',
        parameters=[nav2_params],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # Waypoint follower
    waypoint_follower = Node(
        package='nav2_waypoint_follower',
        executable='waypoint_follower',
        name='waypoint_follower',
        output='screen',
        parameters=[nav2_params],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # Lifecycle manager for navigation
    lifecycle_manager_navigation = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_navigation',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time},
                    {'autostart': True},
                    {'node_names': ['planner_server',
                                   'controller_server',
                                   'recoveries_server',
                                   'bt_navigator',
                                   'waypoint_follower']}]
    )

    # RViz for navigation
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': use_sim_time}],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    # Parking assistance node
    parking_assistant = Node(
        package=pkg_name,
        executable='parking_assistant',
        name='parking_assistant',
        output='screen',
        parameters=[nav2_params],
        remappings=[('/tf', 'tf'), ('/tf_static', 'tf_static')]
    )

    return LaunchDescription([
        # Launch the robot display
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(pkg_share, 'launch', 'display.launch.py'))
        ),
        
        # Navigation nodes
        map_server,
        amcl,
        lifecycle_manager,
        planner,
        controller,
        recoveries,
        bt_navigator,
        waypoint_follower,
        lifecycle_manager_navigation,
        rviz,
        parking_assistant
    ])