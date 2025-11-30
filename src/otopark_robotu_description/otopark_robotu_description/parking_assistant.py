#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from tf2_ros import TransformListener, Buffer
import tf2_geometry_msgs
import math
import numpy as np


class ParkingAssistant(Node):
    def __init__(self):
        super().__init__('parking_assistant')
        
        # Parameters
        self.declare_parameter('parking_spot_width', 2.5)
        self.declare_parameter('parking_spot_length', 5.0)
        self.declare_parameter('robot_width', 0.45)
        self.declare_parameter('robot_length', 0.35)
        self.declare_parameter('safety_margin', 0.2)
        
        self.parking_spot_width = self.get_parameter('parking_spot_width').value
        self.parking_spot_length = self.get_parameter('parking_spot_length').value
        self.robot_width = self.get_parameter('robot_width').value
        self.robot_length = self.get_parameter('robot_length').value
        self.safety_margin = self.get_parameter('safety_margin').value
        
        # Subscribers
        self.scan_sub = self.create_subscription(
            LaserScan,
            '/otopark_robotu/scan',
            self.scan_callback,
            10)
            
        self.odom_sub = self.create_subscription(
            Odometry,
            '/otopark_robotu/odom',
            self.odom_callback,
            10)
        
        # Publisher
        self.cmd_vel_pub = self.create_publisher(Twist, '/otopark_robotu/cmd_vel', 10)
        
        # TF
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        
        # State variables
        self.current_scan = None
        self.current_pose = None
        self.parking_mode = None  # 'parallel' or 'perpendicular'
        self.parking_state = 'searching'  # 'searching', 'approaching', 'parking', 'done'
        self.target_parking_spot = None
        
        # Timer for control loop
        self.timer = self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info('Parking Assistant initialized')

    def scan_callback(self, msg):
        self.current_scan = msg

    def odom_callback(self, msg):
        self.current_pose = msg.pose.pose

    def detect_parking_spots(self):
        """Detect available parking spots from laser scan data"""
        if self.current_scan is None:
            return []
            
        spots = []
        ranges = self.current_scan.ranges
        angle_increment = self.current_scan.angle_increment
        angle_min = self.current_scan.angle_min
        
        # Simple spot detection algorithm
        i = 0
        while i < len(ranges):
            if math.isinf(ranges[i]) or ranges[i] > 10.0:
                i += 1
                continue
                
            # Check if this could be the start of a parking spot
            if ranges[i] > self.parking_spot_width - self.safety_margin:
                start_angle = angle_min + i * angle_increment
                start_distance = ranges[i]
                
                # Look for the end of the spot
                j = i + 1
                while j < len(ranges) and (math.isinf(ranges[j]) or ranges[j] > self.parking_spot_width - self.safety_margin):
                    j += 1
                    
                if j < len(ranges):
                    end_angle = angle_min + j * angle_increment
                    end_distance = ranges[j]
                    
                    # Calculate spot width
                    spot_width = abs(start_distance * math.cos(start_angle) - end_distance * math.cos(end_angle))
                    
                    if spot_width > self.parking_spot_width - self.safety_margin:
                        # Found a potential parking spot
                        spot_center_angle = (start_angle + end_angle) / 2
                        spot_distance = (start_distance + end_distance) / 2
                        
                        spots.append({
                            'angle': spot_center_angle,
                            'distance': spot_distance,
                            'width': spot_width
                        })
                        
                    i = j
                else:
                    i += 1
            else:
                i += 1
                
        return spots

    def select_parking_spot(self, spots):
        """Select the best parking spot"""
        if not spots:
            return None
            
        # For now, just select the first available spot
        return spots[0]

    def parallel_parking_sequence(self):
        """Execute parallel parking sequence"""
        cmd = Twist()
        
        # Simplified parallel parking sequence
        if self.parking_state == 'approaching':
            # Move forward to align with the parking spot
            cmd.linear.x = 0.1
            cmd.angular.z = 0.0
        elif self.parking_state == 'parking':
            # Execute parking maneuvers
            # This is a simplified version - in reality, this would be more complex
            cmd.linear.x = 0.0
            cmd.angular.z = 0.2  # Turn right
            
        return cmd

    def perpendicular_parking_sequence(self):
        """Execute perpendicular parking sequence"""
        cmd = Twist()
        
        # Simplified perpendicular parking sequence
        if self.parking_state == 'approaching':
            # Move forward toward the parking spot
            cmd.linear.x = 0.1
            cmd.angular.z = 0.0
        elif self.parking_state == 'parking':
            # Turn into the parking spot
            cmd.linear.x = 0.05
            cmd.angular.z = -0.3  # Turn left
            
        return cmd

    def control_loop(self):
        """Main control loop"""
        if self.current_pose is None or self.current_scan is None:
            return
            
        # Detect parking spots
        available_spots = self.detect_parking_spots()
        
        if self.parking_mode is None and available_spots:
            # Select a parking spot and mode
            self.target_parking_spot = self.select_parking_spot(available_spots)
            if self.target_parking_spot:
                # For demonstration, we'll choose parallel parking
                self.parking_mode = 'parallel'
                self.parking_state = 'approaching'
                self.get_logger().info(f'Selected parking spot at angle {self.target_parking_spot["angle"]}')
        
        # Execute parking sequence
        cmd = Twist()
        if self.parking_mode == 'parallel':
            cmd = self.parallel_parking_sequence()
        elif self.parking_mode == 'perpendicular':
            cmd = self.perpendicular_parking_sequence()
            
        # Publish command
        self.cmd_vel_pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    parking_assistant = ParkingAssistant()
    rclpy.spin(parking_assistant)
    parking_assistant.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()