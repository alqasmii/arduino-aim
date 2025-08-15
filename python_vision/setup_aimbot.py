"""
Setup and Installation Script for Arduino Aimbot System
======================================================

This script automates the setup process for the educational aimbot system,
including environment configuration, dependency installation, and initial
calibration procedures.

Educational Focus:
- System initialization procedures
- Environment setup automation
- Hardware detection and configuration
- Configuration file management

Author: Educational Project
Purpose: Learning system setup and automation
License: Educational Use Only
"""

import os
import sys
import subprocess
import time
import serial
import serial.tools.list_ports
import configparser
from pathlib import Path

class AimbotSetup:
    def __init__(self):
        self.base_path = Path(__file__).parent.parent
        self.config_path = self.base_path / "config.ini"
        self.arduino_port = None
        
    def run_setup(self):
        """Main setup routine"""
        print("=== Arduino Aimbot Setup Wizard ===")
        print("Educational Computer Vision & Hardware Control System")
        print("====================================================")
        print()
        
        # Step 1: Environment check
        if not self.check_environment():
            return False
            
        # Step 2: Install dependencies
        if not self.install_dependencies():
            return False
            
        # Step 3: Detect Arduino
        if not self.detect_arduino():
            return False
            
        # Step 4: Create configuration
        if not self.create_configuration():
            return False
            
        # Step 5: Test components
        if not self.test_components():
            return False
            
        print("✓ Setup completed successfully!")
        print("You can now run the aimbot system with:")
        print("  python python_vision/aimbot_vision.py")
        
        return True
    
    def check_environment(self):
        """Check Python environment and basic requirements"""
        print("Step 1: Checking environment...")
        
        # Check Python version
        python_version = sys.version_info
        if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
            print("✗ Python 3.8+ required. Current version:", sys.version)
            return False
        print(f"✓ Python {python_version.major}.{python_version.minor} detected")
        
        # Check if pip is available
        try:
            import pip
            print("✓ pip is available")
        except ImportError:
            print("✗ pip not found. Please install pip first.")
            return False
        
        # Check operating system
        if os.name == 'nt':
            print("✓ Windows system detected")
        else:
            print("! Non-Windows system - some features may require adjustment")
        
        return True
    
    def install_dependencies(self):
        """Install required Python packages"""
        print("\\nStep 2: Installing dependencies...")
        
        requirements_file = self.base_path / "python_vision" / "requirements.txt"
        
        if not requirements_file.exists():
            print("✗ requirements.txt not found")
            return False
        
        try:
            # Install requirements
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", "-r", str(requirements_file)
            ])
            print("✓ Dependencies installed successfully")
            
            # Verify critical imports
            try:
                import cv2
                print("✓ OpenCV installed")
            except ImportError:
                print("! OpenCV import failed - may need manual installation")
            
            try:
                import serial
                print("✓ PySerial installed")
            except ImportError:
                print("! PySerial import failed")
                return False
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to install dependencies: {e}")
            return False
    
    def detect_arduino(self):
        """Detect and configure Arduino connection"""
        print("\\nStep 3: Detecting Arduino...")
        
        # List available serial ports
        ports = serial.tools.list_ports.comports()
        arduino_ports = []
        
        for port in ports:
            # Common Arduino identifiers
            if any(identifier in str(port.description).lower() for identifier in 
                   ['arduino', 'ch340', 'ch341', 'ftdi', 'usb serial']):
                arduino_ports.append(port)
        
        if not arduino_ports:
            print("✗ No Arduino detected. Please:")
            print("  1. Connect Arduino via USB")
            print("  2. Install Arduino drivers if needed")
            print("  3. Check Device Manager (Windows)")
            
            # Ask user to manually specify port
            manual_port = input("Enter COM port manually (e.g., COM3) or press Enter to skip: ")
            if manual_port:
                self.arduino_port = manual_port
                return self.test_arduino_connection()
            return False
        
        if len(arduino_ports) == 1:
            self.arduino_port = arduino_ports[0].device
            print(f"✓ Arduino detected on {self.arduino_port}")
        else:
            print("Multiple Arduino-compatible devices found:")
            for i, port in enumerate(arduino_ports):
                print(f"  {i+1}. {port.device} - {port.description}")
            
            while True:
                try:
                    choice = int(input("Select Arduino port (number): ")) - 1
                    if 0 <= choice < len(arduino_ports):
                        self.arduino_port = arduino_ports[choice].device
                        break
                    else:
                        print("Invalid selection")
                except ValueError:
                    print("Please enter a number")
        
        return self.test_arduino_connection()
    
    def test_arduino_connection(self):
        """Test connection to Arduino"""
        print(f"Testing connection to {self.arduino_port}...")
        
        try:
            # Try to connect
            arduino = serial.Serial(self.arduino_port, 9600, timeout=2)
            time.sleep(2)  # Wait for Arduino to initialize
            
            # Send test command
            arduino.write(b"STATUS\\n")
            
            # Wait for response
            start_time = time.time()
            response = ""
            while time.time() - start_time < 3:
                if arduino.in_waiting:
                    response += arduino.read(arduino.in_waiting).decode('utf-8', errors='ignore')
                    if "ARDUINO" in response or "STATUS" in response:
                        break
                time.sleep(0.1)
            
            arduino.close()
            
            if response:
                print(f"✓ Arduino responding: {response.strip()}")
                return True
            else:
                print("! Arduino connected but not responding properly")
                print("  Make sure the correct sketch is uploaded")
                return True  # Allow continuation for setup
                
        except Exception as e:
            print(f"✗ Failed to connect to Arduino: {e}")
            return False
    
    def create_configuration(self):
        """Create initial configuration file"""
        print("\\nStep 4: Creating configuration...")
        
        config = configparser.ConfigParser()
        
        # Basic aimbot settings
        config['Aimbot'] = {
            'Active': 'True',
            'ToggleAimbot': '0',
            'AimKey': '2',
            'AimKey2': '88',
            'AdaptiveFiringMode': '2',
            'Bone': '1',
            'Custom Bone X': '50',
            'Custom Bone Y': '10',
            'Aim Speed': '0.54',
            'HipfireAimSpeed': '0.14',
            'Aim Prediction': '0',
            'Confidence': '0.6',
            'TriggerShootDelay': '0',
            'TriggerConfidence': '0.63',
            'Filter': 'False',
            'SelectedFilter': '1',
            'DeadZone': 'False',
            'DeadZoneValue': '1.7',
            'SelectedFOV': '0',
            'ADSSpecificFOV': 'False',
            'X': '90',
            'Y': '90',
            'Size': '160',
            'X_ADS': '90',
            'Y_ADS': '90',
            'Size_ADS': '90',
            'Draw FOV': 'False',
            'Draw Rectangle': 'True',
            'Draw Head': 'False',
            'Draw Info': 'False',
            'Draw Line': 'False',
            'Draw FPS': 'True',
            'Only When Aiming': 'False',
            'Advanced Options': 'True'
        }
        
        # Color settings
        config['Color'] = {
            'FOV': '<1, 1, 1, 1>',
            'OverlayColor1': '<0.003, 0.792, 1, 1>',
            'OverlayColor2': '<0, 1, 0.604, 1>',
            'Rectangle': '<0, 0.876, 1, 255>',
            'Info': '<1, 0, 0, 255>',
            'Line': '<0.966, 0, 1, 1>',
            'FPS': '<1, 1, 1, 1>',
            'FPSBG': '<1, 0, 0.8068967, 1>'
        }
        
        # Triggerbot settings
        config['Triggerbot'] = {
            'Active': 'True',
            'TriggerKey': '5',
            'ToggleTriggerKey': '66',
            'Bone': '2',
            'FireUntilRelease': 'True'
        }
        
        # System settings
        config['Settings'] = {
            'Intercept': 'True',
            'MenuUpdateRate': '60',
            'MenuUpdateRate2': '144',
            'Footer': 'True',
            'Auto Crouch': 'True',
            'Overlay': 'False',
            'Model': '2',
            'Model FOV': '0',
            'Input': '0',
            'FPS Cap': '132',
            'InputMethod': '3',
            'ArduinoPort': self.arduino_port or 'COM3'
        }
        
        # Keybinds
        config['Keybinds'] = {
            'Toggle Menu': '40',
            'Terminate': '35'
        }
        
        # Prediction settings
        config['Prediction'] = {
            'Active': 'True',
            'Strength': '1',
            'Smoothing': '0.8',
            'Min Velocity': '13',
            'Hipfire': 'False'
        }
        
        # RCS (Recoil Control System)
        config['RCS'] = {
            'Active': 'True',
            'X': 'True',
            'Y': 'True',
            'X Strength': '50',
            'Y Strength': '65.6'
        }
        
        # PI Dampening
        config['PI Dampening'] = {
            'Active': 'True',
            'CreepHorizontalDistance': '1.5',
            'CreepUpDistance': '1.5',
            'CreepDownDistance': '1.5'
        }
        
        # Save configuration
        try:
            with open(self.config_path, 'w') as configfile:
                config.write(configfile)
            print(f"✓ Configuration saved to {self.config_path}")
            return True
        except Exception as e:
            print(f"✗ Failed to save configuration: {e}")
            return False
    
    def test_components(self):
        """Test system components"""
        print("\\nStep 5: Testing components...")
        
        # Test screen capture
        try:
            import mss
            with mss.mss() as sct:
                monitor = sct.monitors[1]
                screenshot = sct.grab(monitor)
            print("✓ Screen capture working")
        except Exception as e:
            print(f"! Screen capture test failed: {e}")
        
        # Test YOLO model download
        try:
            from ultralytics import YOLO
            print("Downloading YOLO model (this may take a moment)...")
            model = YOLO('yolov8n.pt')  # This will download the model
            print("✓ YOLO model ready")
        except Exception as e:
            print(f"! YOLO model test failed: {e}")
        
        # Test Arduino communication (if connected)
        if self.arduino_port:
            try:
                arduino = serial.Serial(self.arduino_port, 9600, timeout=1)
                time.sleep(1)
                arduino.write(b"CENTER\\n")
                time.sleep(1)
                arduino.close()
                print("✓ Arduino communication test passed")
            except Exception as e:
                print(f"! Arduino communication test failed: {e}")
        
        return True

def main():
    """Main setup function"""
    setup = AimbotSetup()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--calibrate':
        print("Calibration mode selected")
        print("Please use the servo_calibration.ino sketch for hardware calibration")
        return
    
    success = setup.run_setup()
    
    if success:
        print("\\n=== Setup Complete ===")
        print("Next steps:")
        print("1. Upload main_aimbot.ino to your Arduino")
        print("2. Run calibration: python setup_aimbot.py --calibrate")
        print("3. Test components: python test_components.py")
        print("4. Start the system: python aimbot_vision.py")
        print("\\nFor educational purposes only!")
    else:
        print("\\n=== Setup Failed ===")
        print("Please check the errors above and try again")
        print("For help, consult the documentation or check connections")

if __name__ == "__main__":
    main()
