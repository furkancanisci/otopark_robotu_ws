#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue
from sensor_msgs.msg import BatteryState, LaserScan
from geometry_msgs.msg import Twist
import threading
import time


class RobotDiagnostics(Node):
    def __init__(self):
        super().__init__('robot_diagnostics')
        
        # Publishers
        self.diag_pub = self.create_publisher(DiagnosticArray, '/diagnostics', 10)
        
        # Subscribers
        self.battery_sub = self.create_subscription(
            BatteryState,
            '/otopark_robotu/battery_state',
            self.battery_callback,
            10)
            
        self.scan_sub = self.create_subscription(
            LaserScan,
            '/otopark_robotu/scan',
            self.scan_callback,
            10)
            
        self.cmd_vel_sub = self.create_subscription(
            Twist,
            '/otopark_robotu/cmd_vel',
            self.cmd_vel_callback,
            10)
        
        # State variables
        self.battery_state = None
        self.latest_scan = None
        self.latest_cmd_vel = None
        
        # Timer for publishing diagnostics
        self.timer = self.create_timer(1.0, self.publish_diagnostics)
        
        self.get_logger().info('Robot Diagnostics node initialized')

    def battery_callback(self, msg):
        self.battery_state = msg

    def scan_callback(self, msg):
        self.latest_scan = msg

    def cmd_vel_callback(self, msg):
        self.latest_cmd_vel = msg

    def publish_diagnostics(self):
        diag_array = DiagnosticArray()
        diag_array.header.stamp = self.get_clock().now().to_msg()
        
        # Battery status
        battery_status = DiagnosticStatus()
        battery_status.name = "Battery"
        battery_status.hardware_id = "battery_0"
        
        if self.battery_state:
            battery_status.level = DiagnosticStatus.OK if self.battery_state.percentage > 0.2 else DiagnosticStatus.WARN
            battery_status.message = f"Battery level: {self.battery_state.percentage*100:.1f}%"
            battery_status.values.append(KeyValue(key="voltage", value=str(self.battery_state.voltage)))
            battery_status.values.append(KeyValue(key="percentage", value=str(self.battery_state.percentage)))
        else:
            battery_status.level = DiagnosticStatus.STALE
            battery_status.message = "No battery data"
            
        diag_array.status.append(battery_status)
        
        # Laser scan status
        scan_status = DiagnosticStatus()
        scan_status.name = "Laser Scanner"
        scan_status.hardware_id = "laser_0"
        
        if self.latest_scan:
            scan_status.level = DiagnosticStatus.OK
            scan_status.message = "Laser scanner operational"
            scan_status.values.append(KeyValue(key="range_min", value=str(self.latest_scan.range_min)))
            scan_status.values.append(KeyValue(key="range_max", value=str(self.latest_scan.range_max)))
        else:
            scan_status.level = DiagnosticStatus.ERROR
            scan_status.message = "No laser scan data"
            
        diag_array.status.append(scan_status)
        
        # Motion status
        motion_status = DiagnosticStatus()
        motion_status.name = "Motion Controller"
        motion_status.hardware_id = "controller_0"
        
        if self.latest_cmd_vel:
            if abs(self.latest_cmd_vel.linear.x) > 0.01 or abs(self.latest_cmd_vel.angular.z) > 0.01:
                motion_status.level = DiagnosticStatus.OK
                motion_status.message = "Robot in motion"
            else:
                motion_status.level = DiagnosticStatus.OK
                motion_status.message = "Robot stationary"
                
            motion_status.values.append(KeyValue(key="linear_x", value=str(self.latest_cmd_vel.linear.x)))
            motion_status.values.append(KeyValue(key="angular_z", value=str(self.latest_cmd_vel.angular.z)))
        else:
            motion_status.level = DiagnosticStatus.STALE
            motion_status.message = "No motion commands"
            
        diag_array.status.append(motion_status)
        
        # Parking system status
        parking_status = DiagnosticStatus()
        parking_status.name = "Parking Assistant"
        parking_status.hardware_id = "parking_0"
        parking_status.level = DiagnosticStatus.OK
        parking_status.message = "Parking system ready"
        diag_array.status.append(parking_status)
        
        self.diag_pub.publish(diag_array)


def main(args=None):
    rclpy.init(args=args)
    diagnostics = RobotDiagnostics()
    rclpy.spin(diagnostics)
    diagnostics.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()