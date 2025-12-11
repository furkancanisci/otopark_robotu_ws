# Otopark Robotu (Parking Assistant Robot)

This package contains a complete ROS 2 implementation of an autonomous parking assistance robot designed to help vehicles park in tight spaces.

## Robot Overview
<img width="1433" height="493" alt="Ekran Resmi 2025-12-11 10 55 47" src="https://github.com/user-attachments/assets/89a0cbd0-aa35-45e4-b874-ff97e1c3f53d" />

The Otopark Robotu is an innovative autonomous robot specifically designed for parking assistance applications. The robot is equipped with advanced sensors and navigation capabilities that enable it to:

- Navigate autonomously in parking environments
- Detect available parking spots using LIDAR and computer vision
- Execute precise parallel and perpendicular parking maneuvers
- Avoid obstacles and other vehicles
- Communicate status and diagnostic information

### Physical Specifications
- Dimensions: 45cm (L) × 35cm (W) × 30cm (H)
- Weight: ~15kg
- Drive System: Differential drive with two powered wheels
- Power: 24V DC battery system

### Key Features
- **Autonomous Navigation**: Full SLAM and path planning capabilities
- **Sensor Suite**: LIDAR, RGB camera, thermal camera, and ultrasonic sensors
- **Parking Algorithms**: Specialized routines for parallel and perpendicular parking
- **Safety Systems**: Emergency stop button and obstacle detection
- **Real-time Diagnostics**: Comprehensive health monitoring of all systems
- **Simulation Ready**: Complete Gazebo simulation environment

## Sensor Suite

The robot is equipped with a comprehensive array of sensors for navigation and parking assistance:

- **LIDAR Sensor**: 360° scanning with 30m range for environment mapping
- **RGB Camera**: Front-facing camera for visual recognition
- **Thermal Camera**: For enhanced detection in various lighting conditions
- **Ultrasonic Sensors**: Pair of sensors for close-range obstacle detection
- **IMU**: Inertial Measurement Unit for orientation and acceleration data

## Software Architecture

The robot runs on ROS 2 (Robot Operating System 2) with the following key components:

- **Navigation Stack**: Utilizes Nav2 for SLAM, localization, and path planning
- **Control System**: Differential drive controller with precise wheel control
- **Parking Assistant**: Specialized algorithms for parking maneuvers
- **Diagnostic Monitor**: Real-time system health monitoring
- **Visualization**: RViz integration for real-time status display

## Enhanced Capabilities

### 1. Sensor Integration
Complete integration of all sensors with realistic Gazebo plugins for simulation

### 2. Control System
Advanced differential drive control with wheel transmission modeling

### 3. Navigation & Mapping
Full SLAM capabilities with AMCL for precise localization

### 4. Parking Assistance
Specialized algorithms for both parallel and perpendicular parking

### 5. Autonomous Operation
Decision-making logic for goal-oriented navigation and parking

### 6. Enhanced Visualization
Custom RViz configurations with specialized displays for parking operations

### 7. Simulation Environment
Complete Gazebo world with parking lot environment and obstacles

### 8. Diagnostic Systems
Comprehensive real-time monitoring of all robot subsystems

<img width="1408" height="621" alt="Ekran Resmi 2025-12-11 11 04 25" src="https://github.com/user-attachments/assets/37acb214-2508-4081-b197-c97ebe689955" />

## Dependencies

- ROS 2 (Foxy or newer)
- Nav2 Navigation Stack
- Gazebo Robotics Simulator
- xacro
- robot_state_publisher
- joint_state_publisher_gui
- rviz2
- slam_toolbox
- teleop_twist_keyboard

## Installation

Clone this package to your ROS2 workspace:

```bash
cd ~/your_ros2_ws/src
git clone <repository_url>
```

Install dependencies:

```bash
rosdep install -i --from-path src --rosdistro foxy -y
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

### Basic Robot Visualization

To visualize the robot model in RViz:

```bash
ros2 launch otopark_robotu_description display.launch.py
```

### Navigation and Parking Demo

To run the full navigation and parking demonstration:

```bash
ros2 launch otopark_robotu_description navigation.launch.py
```

### Gazebo Simulation

To run the robot in the Gazebo simulation environment:

```bash
ros2 launch otopark_robotu_description gazebo.launch.py
```

## Directory Structure

```
otopark_robotu_description/
├── config/          # Navigation parameters and configuration files
├── launch/          # Launch files for different operational modes
├── maps/            # Pre-built maps for navigation
├── meshes/          # 3D model files for robot components
├── otopark_robotu_description/  # Core Python nodes
├── rviz/            # RViz configuration files
├── test/            # Test files
├── urdf/            # URDF/XACRO robot description files
└── worlds/          # Gazebo simulation world files
```

## Nodes

- **parking_assistant**: Main parking algorithm and spot detection
- **robot_diagnostics**: System health monitoring and reporting

## Launch Files

- **display.launch.py**: Basic robot visualization in RViz
- **navigation.launch.py**: Full navigation and parking capabilities
- **gazebo.launch.py**: Gazebo simulation with robot model

## License

This project is licensed under the Apache License 2.0 - see the LICENSE file for details.
