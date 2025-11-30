# Otopark Robotu Description

This package contains the URDF model and visualization launch files for the Otopark Robotu (Parking Robot).

## Overview

The Otopark Robotu is a robot designed for parking assistance applications. This package provides:
- 3D model of the robot
- URDF/XACRO description
- Visualization tools for RViz
- Launch files for displaying the robot model

## Dependencies

- ROS 2 (tested on Foxy/Focal)
- xacro
- robot_state_publisher
- joint_state_publisher_gui
- rviz2

## Installation

Clone this package to your ROS2 workspace:

```bash
cd ~/your_ros2_ws/src
git clone <repository_url>
```

Build the package:

```bash
cd ~/your_ros2_ws
colcon build --packages-select otopark_robotu_description
```

Source the workspace:

```bash
source install/setup.bash
```

## Usage

To visualize the robot model in RViz:

```bash
ros2 launch otopark_robotu_description display.launch.py
```

This will launch:
- Robot State Publisher
- Joint State Publisher GUI
- RViz visualization

## Directory Structure

```
otopark_robotu_description/
├── launch/          # Launch files
├── meshes/          # 3D model files
├── urdf/            # URDF/XACRO files
├── rviz/            # RViz configuration files
└── test/            # Test files
```

## License

This project is licensed under the Apache License 2.0 - see the LICENSE file for details.
