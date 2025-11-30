# 3D Models Documentation

This document describes the 3D models used in the Otopark Robotu project.

## Mesh Directory Structure

```
meshes/
├── base/
│   └── chassis.stl          # Main robot chassis
├── sensors/
│   ├── camera.obj           # RGB camera model
│   ├── estop.stl            # Emergency stop button
│   └── lidar.dae            # LIDAR sensor
└── wheels/
    └── wheel.stl            # Wheel model (used for both left and right wheels)
```

## Model Details

### Base
- **chassis.stl**: The main body of the robot. This is the primary structural component that all other parts are attached to.

### Wheels
- **wheel.stl**: A simple wheel model used for both left and right wheels. The wheel is positioned and rotated as needed in the URDF.

### Sensors

#### Camera
- **camera.obj**: A 3D model of an RGB camera mounted on the front of the robot for navigation and object detection.

#### LIDAR
- **lidar.dae**: A 3D model of the LIDAR sensor mounted on a mast for 360-degree environmental scanning.

#### Emergency Stop
- **estop.stl**: A 3D model of the emergency stop button for safety purposes.

## Usage in URDF

All meshes are referenced in the [otopark_robotu.xacro](file:///Users/furkancanisci/Desktop/otopark_robotu_ws/src/otopark_robotu_description/urdf/otopark_robotu.xacro) file using the `package://` URI scheme:

```xml
<mesh filename="package://otopark_robotu_description/meshes/[directory]/[filename].[extension]"/>
```

The meshes are used in the `<visual>` elements of various links to provide a realistic representation of the robot in RViz and other visualization tools.