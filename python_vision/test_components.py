"""
Component Testing Script for Arduino Aimbot System
=================================================

This script tests individual components of the aimbot system to verify
proper installation and functionality before running the main system.

Educational Focus:
- Component isolation testing
- System diagnostics
- Hardware verification
- Software dependency checking

Author: Educational Project
Purpose: Learning system testing and diagnostics
License: Educational Use Only
"""

import sys
import time
import threading
import os
from pathlib import Path

class ComponentTester:
    def __init__(self):
        self.base_path = Path(__file__).parent.parent
        self.results = {}
        
    def run_all_tests(self):
        """Run comprehensive component testing"""
        print("=== Arduino Aimbot Component Testing ===")
        print("Educational System Diagnostics")
        print("=====================================")
        print()
        
        tests = [
            ("Python Environment", self.test_python_environment),
            ("Required Libraries", self.test_libraries),
            ("Screen Capture", self.test_screen_capture),
            ("Computer Vision", self.test_computer_vision),
            ("Arduino Communication", self.test_arduino_communication),
            ("Configuration System", self.test_configuration),
            ("Performance Benchmarks", self.test_performance)
        ]
        
        for test_name, test_function in tests:
            print(f"Testing {test_name}...")
            print("-" * (len(test_name) + 8))
            
            try:
                result = test_function()
                self.results[test_name] = result
                if result:
                    print("✓ PASSED")
                else:
                    print("✗ FAILED")
            except Exception as e:
                print(f"✗ ERROR: {e}")
                self.results[test_name] = False
            
            print()
        
        self.display_summary()
    
    def test_python_environment(self):
        """Test Python environment and version"""
        print(f"Python Version: {sys.version}")
        
        # Check Python version
        if sys.version_info < (3, 8):
            print("! Python 3.8+ required")
            return False
        
        # Check platform
        import platform
        print(f"Platform: {platform.system()} {platform.release()}")
        
        # Check architecture
        print(f"Architecture: {platform.architecture()[0]}")
        
        # Check available memory
        try:
            import psutil
            memory = psutil.virtual_memory()
            print(f"Available RAM: {memory.available / (1024**3):.1f} GB")
            
            if memory.available < 2 * (1024**3):  # Less than 2GB
                print("! Low memory - may affect performance")
        except ImportError:
            print("! psutil not available - cannot check memory")
        
        return True
    
    def test_libraries(self):
        """Test required library imports"""
        libraries = {
            'numpy': 'numpy',
            'opencv-python': 'cv2',
            'pyserial': 'serial',
            'ultralytics': 'ultralytics',
            'mss': 'mss',
            'configparser': 'configparser',
            'pathlib': 'pathlib'
        }
        
        success = True
        
        for lib_name, import_name in libraries.items():
            try:
                __import__(import_name)
                print(f"✓ {lib_name} imported successfully")
            except ImportError as e:
                print(f"✗ {lib_name} import failed: {e}")
                success = False
        
        return success
    
    def test_screen_capture(self):
        """Test screen capture functionality"""
        try:
            import mss
            import numpy as np
            
            # Initialize screen capture
            sct = mss.mss()
            
            # Get monitor info
            monitors = sct.monitors
            print(f"Detected monitors: {len(monitors)-1}")  # -1 for virtual monitor
            
            for i, monitor in enumerate(monitors[1:], 1):
                print(f"  Monitor {i}: {monitor['width']}x{monitor['height']}")
            
            # Test capture
            monitor = monitors[1]  # Primary monitor
            
            # Capture small region for testing
            test_region = {
                'top': monitor['height'] // 2 - 50,
                'left': monitor['width'] // 2 - 50,
                'width': 100,
                'height': 100
            }
            
            screenshot = sct.grab(test_region)
            img_array = np.array(screenshot)
            
            print(f"Test capture: {img_array.shape} shape")
            print(f"Capture successful: {len(img_array) > 0}")
            
            return len(img_array) > 0
            
        except Exception as e:
            print(f"Screen capture failed: {e}")
            return False
    
    def test_computer_vision(self):
        """Test computer vision components"""
        try:
            import cv2
            import numpy as np
            
            print(f"OpenCV Version: {cv2.__version__}")
            
            # Test basic image operations
            test_image = np.zeros((100, 100, 3), dtype=np.uint8)
            
            # Test color conversion
            gray_image = cv2.cvtColor(test_image, cv2.COLOR_BGR2GRAY)
            print("✓ Color conversion working")
            
            # Test image filtering
            blurred = cv2.GaussianBlur(test_image, (5, 5), 0)
            print("✓ Image filtering working")
            
            # Test YOLO model loading
            try:
                from ultralytics import YOLO
                
                print("Loading YOLO model...")
                model = YOLO('yolov8n.pt')  # Will download if not present
                print("✓ YOLO model loaded successfully")
                
                # Test inference on dummy image
                test_img = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
                results = model(test_img, verbose=False)
                print("✓ YOLO inference working")
                
            except Exception as e:
                print(f"! YOLO test failed: {e}")
                return False
            
            return True
            
        except Exception as e:
            print(f"Computer vision test failed: {e}")
            return False
    
    def test_arduino_communication(self):
        """Test Arduino communication"""
        try:
            import serial
            import serial.tools.list_ports
            
            # List available ports
            ports = serial.tools.list_ports.comports()
            print(f"Available serial ports: {len(ports)}")
            
            arduino_ports = []
            for port in ports:
                print(f"  {port.device}: {port.description}")
                if any(term in str(port.description).lower() for term in 
                       ['arduino', 'ch340', 'ch341', 'ftdi']):
                    arduino_ports.append(port)
            
            if not arduino_ports:
                print("! No Arduino detected")
                print("  Connect Arduino and try again")
                return False
            
            # Test connection to first Arduino
            arduino_port = arduino_ports[0].device
            print(f"Testing connection to {arduino_port}...")
            
            try:
                # Try to connect
                arduino = serial.Serial(arduino_port, 9600, timeout=2)
                time.sleep(2)  # Arduino initialization time
                
                # Send test command
                arduino.write(b"STATUS\\n")
                
                # Wait for response
                start_time = time.time()
                response = ""
                while time.time() - start_time < 3:
                    if arduino.in_waiting:
                        data = arduino.read(arduino.in_waiting)
                        response += data.decode('utf-8', errors='ignore')
                    time.sleep(0.1)
                
                arduino.close()
                
                if response:
                    print(f"✓ Arduino response: {response.strip()}")
                    return True
                else:
                    print("! Arduino connected but not responding")
                    print("  Check if correct sketch is uploaded")
                    return False
                    
            except Exception as e:
                print(f"! Connection failed: {e}")
                return False
                
        except Exception as e:
            print(f"Arduino communication test failed: {e}")
            return False
    
    def test_configuration(self):
        """Test configuration system"""
        try:
            import configparser
            
            # Test config file creation
            config = configparser.ConfigParser()
            
            # Add test sections
            config['Test'] = {
                'setting1': 'value1',
                'setting2': 'value2'
            }
            
            # Test writing
            test_config_path = self.base_path / "test_config.ini"
            with open(test_config_path, 'w') as f:
                config.write(f)
            print("✓ Config writing working")
            
            # Test reading
            config_read = configparser.ConfigParser()
            config_read.read(test_config_path)
            
            if 'Test' in config_read and config_read['Test']['setting1'] == 'value1':
                print("✓ Config reading working")
            else:
                print("✗ Config reading failed")
                return False
            
            # Cleanup
            test_config_path.unlink()
            print("✓ Config cleanup successful")
            
            return True
            
        except Exception as e:
            print(f"Configuration test failed: {e}")
            return False
    
    def test_performance(self):
        """Test system performance benchmarks"""
        try:
            import time
            import threading
            import numpy as np
            
            # CPU Performance Test
            print("Testing CPU performance...")
            start_time = time.time()
            
            # Matrix multiplication benchmark
            size = 500
            a = np.random.random((size, size))
            b = np.random.random((size, size))
            c = np.dot(a, b)
            
            cpu_time = time.time() - start_time
            print(f"Matrix multiplication ({size}x{size}): {cpu_time:.3f}s")
            
            if cpu_time > 5.0:
                print("! Slow CPU performance detected")
            
            # Memory allocation test
            print("Testing memory allocation...")
            start_time = time.time()
            
            large_array = np.zeros((1000, 1000, 10), dtype=np.uint8)
            memory_time = time.time() - start_time
            print(f"Large array allocation: {memory_time:.3f}s")
            
            del large_array  # Free memory
            
            # Threading test
            print("Testing threading...")
            results = []
            
            def thread_test():
                time.sleep(0.1)
                results.append(threading.current_thread().name)
            
            threads = []
            for i in range(5):
                t = threading.Thread(target=thread_test)
                threads.append(t)
                t.start()
            
            for t in threads:
                t.join()
            
            if len(results) == 5:
                print("✓ Threading working correctly")
            else:
                print("! Threading issues detected")
                return False
            
            # Overall performance assessment
            if cpu_time < 2.0 and memory_time < 0.1:
                print("✓ Good system performance")
                return True
            elif cpu_time < 5.0 and memory_time < 0.5:
                print("! Moderate system performance")
                return True
            else:
                print("! Poor system performance - may affect real-time operation")
                return False
                
        except Exception as e:
            print(f"Performance test failed: {e}")
            return False
    
    def display_summary(self):
        """Display test summary"""
        print("=" * 50)
        print("COMPONENT TEST SUMMARY")
        print("=" * 50)
        
        passed = 0
        total = len(self.results)
        
        for test_name, result in self.results.items():
            status = "✓ PASSED" if result else "✗ FAILED"
            print(f"{test_name:<25} {status}")
            if result:
                passed += 1
        
        print("-" * 50)
        print(f"Tests Passed: {passed}/{total}")
        
        if passed == total:
            print("✓ ALL TESTS PASSED - System ready!")
        elif passed >= total * 0.8:
            print("! MOSTLY WORKING - Some issues detected")
        else:
            print("✗ MULTIPLE FAILURES - Check installation")
        
        print()
        print("Recommendations:")
        
        if not self.results.get("Required Libraries", True):
            print("- Install missing libraries: pip install -r requirements.txt")
        
        if not self.results.get("Arduino Communication", True):
            print("- Check Arduino connection and driver installation")
            print("- Upload the correct Arduino sketch (main_aimbot.ino)")
        
        if not self.results.get("Computer Vision", True):
            print("- Check OpenCV installation")
            print("- Verify YOLO model download")
        
        if not self.results.get("Performance Benchmarks", True):
            print("- Consider upgrading hardware for better performance")
            print("- Close unnecessary applications")
        
        print()
        print("Next Steps:")
        print("1. Fix any failed tests")
        print("2. Run setup: python setup_aimbot.py")
        print("3. Start system: python aimbot_vision.py")

def main():
    """Main testing function"""
    tester = ComponentTester()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--quick':
            # Quick test mode
            print("Running quick component tests...")
            essential_tests = [
                ("Python Environment", tester.test_python_environment),
                ("Required Libraries", tester.test_libraries)
            ]
            
            for test_name, test_function in essential_tests:
                print(f"Testing {test_name}...")
                result = test_function()
                print("✓ PASSED" if result else "✗ FAILED")
                print()
        else:
            print("Usage: python test_components.py [--quick]")
    else:
        # Full test suite
        tester.run_all_tests()

if __name__ == "__main__":
    main()
