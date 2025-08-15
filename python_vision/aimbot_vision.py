"""
Arduino Aimbot Vision System - Educational Implementation
========================================================

This module implements a computer vision system for educational purposes,
demonstrating object detection, tracking, and hardware control integration.

Author: Educational Project
Purpose: Learning computer vision and hardware integration
License: Educational Use Only
"""

import cv2
import numpy as np
import serial
import time
import threading
import configparser
import os
from ultralytics import YOLO
import pygetwindow as gw
import mss
from collections import deque
import math

class AimbotVision:
    def __init__(self, config_path="config.ini"):
        """Initialize the aimbot vision system"""
        self.config = configparser.ConfigParser()
        self.load_config(config_path)
        
        # Initialize components
        self.model = None
        self.arduino = None
        self.screen_capture = None
        self.target_queue = deque(maxlen=10)
        self.running = False
        
        # Vision parameters
        self.fov_x = int(self.config.get('Aimbot', 'X', fallback='90'))
        self.fov_y = int(self.config.get('Aimbot', 'Y', fallback='90'))
        self.fov_size = int(self.config.get('Aimbot', 'Size', fallback='160'))
        self.confidence_threshold = float(self.config.get('Aimbot', 'Confidence', fallback='0.6'))
        
        # Movement parameters
        self.aim_speed = float(self.config.get('Aimbot', 'Aim Speed', fallback='0.54'))
        self.hipfire_speed = float(self.config.get('Aimbot', 'HipfireAimSpeed', fallback='0.14'))
        
        # Prediction parameters
        self.prediction_active = self.config.getboolean('Prediction', 'Active', fallback=True)
        self.prediction_strength = float(self.config.get('Prediction', 'Strength', fallback='1.0'))
        self.prediction_smoothing = float(self.config.get('Prediction', 'Smoothing', fallback='0.8'))
        
        # Initialize screen capture
        self.setup_screen_capture()
        
    def load_config(self, config_path):
        """Load configuration from INI file"""
        if os.path.exists(config_path):
            self.config.read(config_path)
        else:
            self.create_default_config(config_path)
            
    def create_default_config(self, config_path):
        """Create default configuration file"""
        default_config = """
[Aimbot]
Active=True
ToggleAimbot=0
AimKey=2
AimKey2=88
AdaptiveFiringMode=2
Bone=1
Custom Bone X=50
Custom Bone Y=10
Aim Speed=0.54
HipfireAimSpeed=0.14
Aim Prediction=0
Confidence=0.6
TriggerShootDelay=0
TriggerConfidence=0.63
Filter=False
SelectedFilter=1
DeadZone=False
DeadZoneValue=1.7
SelectedFOV=0
ADSSpecificFOV=False
X=90
Y=90
Size=160
X_ADS=90
Y_ADS=90
Size_ADS=90
Draw FOV=False
Draw Rectangle=True
Draw Head=False
Draw Info=False
Draw Line=False
Draw FPS=True
Only When Aiming=False
Advanced Options=True

[Color]
FOV=<1, 1, 1, 1>
OverlayColor1=<0.003, 0.792, 1, 1>
OverlayColor2=<0, 1, 0.604, 1>
Rectangle=<0, 0.876, 1, 255>
Info=<1, 0, 0, 255>
Line=<0.966, 0, 1, 1>
FPS=<1, 1, 1, 1>
FPSBG=<1, 0, 0.8068967, 1>

[Triggerbot]
Active=True
TriggerKey=5
ToggleTriggerKey=66
Bone=2
FireUntilRelease=True

[Settings]
Intercept=True
MenuUpdateRate=60
MenuUpdateRate2=144
Footer=True
Auto Crouch=True
Overlay=False
Model=2
Model FOV=0
Input=0
FPS Cap=132
InputMethod=3

[Prediction]
Active=True
Strength=1
Smoothing=0.8
Min Velocity=13
Hipfire=False

[RCS]
Active=True
X=True
Y=True
X Strength=50
Y Strength=65.6
"""
        
        with open(config_path, 'w') as f:
            f.write(default_config)
        self.config.read(config_path)
    
    def setup_screen_capture(self):
        """Initialize screen capture using MSS"""
        self.screen_capture = mss.mss()
        
    def initialize_model(self):
        """Initialize YOLO model for object detection"""
        try:
            # Using YOLOv8 for demonstration - in practice, you'd train on specific targets
            self.model = YOLO('yolov8n.pt')  # Nano version for speed
            print("✓ YOLO model loaded successfully")
        except Exception as e:
            print(f"✗ Failed to load YOLO model: {e}")
            return False
        return True
    
    def connect_arduino(self, port='COM3', baudrate=9600):
        """Connect to Arduino via serial"""
        try:
            self.arduino = serial.Serial(port, baudrate, timeout=1)
            time.sleep(2)  # Wait for Arduino to initialize
            print(f"✓ Connected to Arduino on {port}")
            return True
        except Exception as e:
            print(f"✗ Failed to connect to Arduino: {e}")
            return False
    
    def capture_screen_region(self):
        """Capture the FOV region of the screen"""
        # Get screen dimensions
        monitor = self.screen_capture.monitors[1]  # Primary monitor
        screen_width = monitor['width']
        screen_height = monitor['height']
        
        # Calculate FOV region
        center_x = screen_width // 2
        center_y = screen_height // 2
        
        # Adjust based on config
        fov_left = center_x - self.fov_size // 2 + self.fov_x - 90
        fov_top = center_y - self.fov_size // 2 + self.fov_y - 90
        fov_right = fov_left + self.fov_size
        fov_bottom = fov_top + self.fov_size
        
        # Define capture region
        capture_region = {
            'top': fov_top,
            'left': fov_left,
            'width': self.fov_size,
            'height': self.fov_size
        }
        
        # Capture the region
        screenshot = self.screen_capture.grab(capture_region)
        frame = np.array(screenshot)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        
        return frame
    
    def detect_targets(self, frame):
        """Detect targets in the frame using YOLO"""
        if self.model is None:
            return []
        
        # Run inference
        results = self.model(frame, conf=self.confidence_threshold, verbose=False)
        
        targets = []
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    # Extract box coordinates
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = box.conf[0].cpu().numpy()
                    class_id = int(box.cls[0].cpu().numpy())
                    
                    # Calculate center point
                    center_x = (x1 + x2) / 2
                    center_y = (y1 + y2) / 2
                    
                    # Filter based on class (e.g., person = 0 in COCO dataset)
                    if class_id == 0:  # Person class
                        targets.append({
                            'x': center_x,
                            'y': center_y,
                            'confidence': confidence,
                            'bbox': (x1, y1, x2, y2),
                            'timestamp': time.time()
                        })
        
        return targets
    
    def predict_target_position(self, target_history):
        """Predict future target position based on movement history"""
        if not self.prediction_active or len(target_history) < 2:
            return target_history[-1] if target_history else None
        
        # Simple linear prediction
        latest = target_history[-1]
        previous = target_history[-2]
        
        # Calculate velocity
        dt = latest['timestamp'] - previous['timestamp']
        if dt <= 0:
            return latest
        
        velocity_x = (latest['x'] - previous['x']) / dt
        velocity_y = (latest['y'] - previous['y']) / dt
        
        # Predict position based on aim speed delay
        prediction_time = self.aim_speed * self.prediction_strength
        
        predicted_x = latest['x'] + velocity_x * prediction_time
        predicted_y = latest['y'] + velocity_y * prediction_time
        
        # Apply smoothing
        smoothed_x = latest['x'] + (predicted_x - latest['x']) * self.prediction_smoothing
        smoothed_y = latest['y'] + (predicted_y - latest['y']) * self.prediction_smoothing
        
        return {
            'x': smoothed_x,
            'y': smoothed_y,
            'confidence': latest['confidence'],
            'predicted': True
        }
    
    def calculate_servo_angles(self, target_x, target_y, frame_width, frame_height):
        """Calculate servo angles based on target position"""
        # Convert pixel coordinates to relative position (-1 to 1)
        rel_x = (target_x - frame_width / 2) / (frame_width / 2)
        rel_y = (target_y - frame_height / 2) / (frame_height / 2)
        
        # Apply deadzone
        deadzone = float(self.config.get('Aimbot', 'DeadZoneValue', fallback='1.7'))
        if self.config.getboolean('Aimbot', 'DeadZone', fallback=False):
            if abs(rel_x) < deadzone / 100 and abs(rel_y) < deadzone / 100:
                return None, None
        
        # Calculate angles (servo range typically 0-180 degrees)
        # Map relative position to servo movement
        servo_x_angle = 90 + rel_x * 45  # ±45 degrees from center
        servo_y_angle = 90 + rel_y * 45  # ±45 degrees from center
        
        # Clamp to servo limits
        servo_x_angle = max(0, min(180, servo_x_angle))
        servo_y_angle = max(0, min(180, servo_y_angle))
        
        return servo_x_angle, servo_y_angle
    
    def send_servo_command(self, x_angle, y_angle):
        """Send servo position command to Arduino"""
        if self.arduino is None:
            return
        
        try:
            # Format: "X:angle,Y:angle\\n"
            command = f"X:{int(x_angle)},Y:{int(y_angle)}\\n"
            self.arduino.write(command.encode())
        except Exception as e:
            print(f"Error sending servo command: {e}")
    
    def draw_overlay(self, frame, targets, selected_target=None):
        """Draw visual overlay on frame"""
        height, width = frame.shape[:2]
        
        # Draw FOV rectangle
        if self.config.getboolean('Aimbot', 'Draw Rectangle', fallback=True):
            cv2.rectangle(frame, (0, 0), (width-1, height-1), (0, 255, 255), 2)
        
        # Draw crosshair
        center_x, center_y = width // 2, height // 2
        cv2.line(frame, (center_x-10, center_y), (center_x+10, center_y), (255, 255, 255), 1)
        cv2.line(frame, (center_x, center_y-10), (center_x, center_y+10), (255, 255, 255), 1)
        
        # Draw targets
        for target in targets:
            x, y = int(target['x']), int(target['y'])
            confidence = target['confidence']
            
            # Target circle
            color = (0, 255, 0) if target == selected_target else (0, 0, 255)
            cv2.circle(frame, (x, y), 5, color, 2)
            
            # Confidence text
            if self.config.getboolean('Aimbot', 'Draw Info', fallback=False):
                cv2.putText(frame, f"{confidence:.2f}", (x+10, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
        
        # Draw selected target line
        if selected_target and self.config.getboolean('Aimbot', 'Draw Line', fallback=False):
            target_x, target_y = int(selected_target['x']), int(selected_target['y'])
            cv2.line(frame, (center_x, center_y), (target_x, target_y), (255, 0, 255), 2)
        
        # Draw FPS
        if self.config.getboolean('Aimbot', 'Draw FPS', fallback=True):
            fps_text = f"FPS: {self.fps:.1f}" if hasattr(self, 'fps') else "FPS: --"
            cv2.putText(frame, fps_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        return frame
    
    def select_best_target(self, targets):
        """Select the best target based on confidence and distance to center"""
        if not targets:
            return None
        
        frame_center_x = self.fov_size / 2
        frame_center_y = self.fov_size / 2
        
        best_target = None
        best_score = 0
        
        for target in targets:
            # Calculate distance to center
            distance = math.sqrt((target['x'] - frame_center_x)**2 + (target['y'] - frame_center_y)**2)
            
            # Normalize distance (closer = better)
            max_distance = math.sqrt(frame_center_x**2 + frame_center_y**2)
            distance_score = 1 - (distance / max_distance)
            
            # Combined score (confidence + distance)
            score = target['confidence'] * 0.7 + distance_score * 0.3
            
            if score > best_score:
                best_score = score
                best_target = target
        
        return best_target
    
    def run(self):
        """Main execution loop"""
        print("Starting Aimbot Vision System...")
        
        # Initialize components
        if not self.initialize_model():
            return
        
        if not self.connect_arduino():
            print("Warning: Arduino not connected, running in simulation mode")
        
        self.running = True
        fps_counter = 0
        fps_start_time = time.time()
        
        print("✓ System initialized successfully")
        print("Press 'q' to quit, 'c' to recalibrate")
        
        try:
            while self.running:
                frame_start_time = time.time()
                
                # Capture screen
                frame = self.capture_screen_region()
                
                # Detect targets
                targets = self.detect_targets(frame)
                
                # Select best target
                selected_target = self.select_best_target(targets)
                
                if selected_target:
                    # Apply prediction if enabled
                    self.target_queue.append(selected_target)
                    predicted_target = self.predict_target_position(list(self.target_queue))
                    
                    if predicted_target:
                        # Calculate servo angles
                        servo_x, servo_y = self.calculate_servo_angles(
                            predicted_target['x'], predicted_target['y'],
                            self.fov_size, self.fov_size
                        )
                        
                        # Send to Arduino
                        if servo_x is not None and servo_y is not None:
                            self.send_servo_command(servo_x, servo_y)
                
                # Draw overlay
                display_frame = self.draw_overlay(frame, targets, selected_target)
                
                # Calculate FPS
                fps_counter += 1
                if fps_counter >= 30:
                    fps_time = time.time() - fps_start_time
                    self.fps = fps_counter / fps_time
                    fps_counter = 0
                    fps_start_time = time.time()
                
                # Display frame
                cv2.imshow('Aimbot Vision - Educational', display_frame)
                
                # Handle input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('c'):
                    print("Recalibrating...")
                    # Add calibration routine here
                
                # FPS limiting
                frame_time = time.time() - frame_start_time
                target_frame_time = 1.0 / int(self.config.get('Settings', 'FPS Cap', fallback='60'))
                if frame_time < target_frame_time:
                    time.sleep(target_frame_time - frame_time)
                    
        except KeyboardInterrupt:
            print("\\nShutdown requested...")
        except Exception as e:
            print(f"Error in main loop: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("Cleaning up...")
        self.running = False
        
        if self.arduino:
            self.arduino.close()
        
        cv2.destroyAllWindows()
        print("✓ Cleanup complete")

def main():
    """Main entry point"""
    print("=== Arduino Aimbot Vision System ===")
    print("Educational Implementation")
    print("=====================================")
    
    # Initialize and run the system
    aimbot = AimbotVision()
    aimbot.run()

if __name__ == "__main__":
    main()
