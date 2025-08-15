# Quick Start Guide - Arduino Aimbot Educational System

## Overview
This guide will help you quickly set up and run the educational Arduino aimbot system for learning computer vision and hardware control concepts.

⚠️ **IMPORTANT: Educational Purpose Only** ⚠️
This system is designed exclusively for educational purposes to teach:
- Computer vision fundamentals
- Hardware interfacing
- Real-time system design
- Serial communication protocols

## Prerequisites

### Hardware Requirements
- Arduino Uno or Nano
- 2x Servo motors (SG90 or similar)
- Pan/tilt bracket assembly
- USB cable for Arduino
- Jumper wires
- Breadboard (optional)
- Computer with USB ports

### Software Requirements
- Windows 10/11 (primary support)
- Python 3.8 or higher
- Arduino IDE
- 8GB+ RAM (recommended)

## Quick Setup (15 minutes)

### Step 1: Hardware Assembly
```
Arduino Pin Connections:
┌─────────────────┐
│ Arduino Uno     │
├─────────────────┤
│ Pin 9  → Servo X (Pan)
│ Pin 10 → Servo Y (Tilt)
│ 5V     → Servo Power (Red)
│ GND    → Servo Ground (Brown/Black)
└─────────────────┘
```

### Step 2: Arduino Programming
1. Open Arduino IDE
2. Load `arduino_code/main_aimbot/main_aimbot.ino`
3. Select your Arduino board and COM port
4. Upload the sketch
5. Verify upload success in Serial Monitor

### Step 3: Python Environment Setup
```powershell
# Create virtual environment
python -m venv aimbot_env

# Activate environment
aimbot_env\Scripts\activate

# Install dependencies
pip install -r python_vision/requirements.txt
```

### Step 4: System Configuration
```powershell
# Run setup wizard
python python_vision/setup_aimbot.py

# Test components
python python_vision/test_components.py
```

### Step 5: Calibration
```powershell
# Upload calibration sketch to Arduino
# Load: arduino_code/calibration/servo_calibration.ino

# Run calibration
python python_vision/setup_aimbot.py --calibrate
```

### Step 6: Run the System
```powershell
python python_vision/aimbot_vision.py
```

## Basic Operation

### Controls
- **Q**: Quit the system
- **C**: Recalibrate servos
- **ESC**: Emergency stop

### Visual Interface
- Green circle: Detected target
- Red circle: Selected target
- White crosshair: Center reference
- Yellow rectangle: Field of view
- FPS counter: System performance

### Configuration
Edit `config.ini` to adjust:
- Detection sensitivity
- Movement speed
- Visual overlays
- Arduino communication settings

## Troubleshooting

### Common Issues

#### "Arduino not detected"
1. Check USB connection
2. Install Arduino drivers
3. Verify COM port in Device Manager
4. Try different USB cable

#### "Import errors" during setup
1. Ensure Python 3.8+ is installed
2. Use virtual environment
3. Update pip: `python -m pip install --upgrade pip`
4. Install requirements again

#### "YOLO model download failed"
1. Check internet connection
2. Manually download: [YOLOv8 Models](https://github.com/ultralytics/ultralytics)
3. Place in Python environment's cache folder

#### "Screen capture not working"
1. Run as administrator (Windows)
2. Check antivirus software
3. Verify screen capture permissions

#### "Servos not moving smoothly"
1. Check power supply (5V recommended)
2. Verify wiring connections
3. Run servo calibration sketch
4. Adjust movement speed in config

### Performance Optimization

#### For Better FPS:
- Lower FPS cap in config
- Reduce FOV size
- Use smaller YOLO model
- Close unnecessary applications

#### For Better Accuracy:
- Increase confidence threshold
- Use larger YOLO model
- Improve lighting conditions
- Calibrate servo limits properly

## Learning Exercises

### Beginner Level
1. **Basic Setup**: Follow this guide completely
2. **Servo Control**: Modify Arduino code to add new movements
3. **Configuration**: Experiment with different settings

### Intermediate Level
1. **Custom Detection**: Train YOLO on custom objects
2. **Prediction Algorithms**: Implement target tracking
3. **Communication Protocol**: Add new Arduino commands

### Advanced Level
1. **Multi-Target**: Handle multiple simultaneous targets
2. **Machine Learning**: Implement learning-based prediction
3. **Real-time Optimization**: Optimize for minimal latency

## Code Structure

```
arduino_aimbot/
├── arduino_code/           # Arduino sketches
│   ├── main_aimbot/       # Main control system
│   └── calibration/       # Servo calibration
├── python_vision/         # Python computer vision
│   ├── aimbot_vision.py   # Main application
│   ├── setup_aimbot.py    # Setup wizard
│   └── test_components.py # Component testing
├── docs/                  # Documentation
├── hardware_design/       # Wiring guides
└── config.ini            # System configuration
```

## Safety Guidelines

### Hardware Safety
- Use appropriate power supply for servos
- Check wiring before powering on
- Secure mechanical assembly
- Monitor for overheating

### Software Safety
- Test in safe environment only
- Respect software terms of service
- Use ethical AI practices
- Report any security concerns

## Educational Resources

### Computer Vision Concepts
- Object detection algorithms
- Image processing pipelines
- Real-time video analysis
- Machine learning in vision

### Hardware Integration
- Serial communication protocols
- Servo motor control
- Timing and synchronization
- Hardware abstraction layers

### System Design
- Real-time constraints
- Configuration management
- Error handling strategies
- Performance optimization

## Support and Community

### Getting Help
1. Check troubleshooting section above
2. Review Arduino Serial Monitor output
3. Run component tests for diagnostics
4. Consult documentation for advanced topics

### Contributing
This educational project welcomes contributions that:
- Improve documentation clarity
- Add safety features
- Enhance learning value
- Fix bugs or issues

## Next Steps

After completing the quick start:

1. **Experiment**: Try different configurations
2. **Learn**: Study the code and understand each component
3. **Modify**: Make small changes and observe results
4. **Expand**: Add new features or capabilities
5. **Share**: Document your learning journey

## Legal and Ethical Notes

### Educational Use Only
- This system is designed for learning purposes
- Use in controlled, private environments only
- Respect all applicable laws and regulations
- Consider ethical implications of automation

### Responsible Development
- Understand the technology you're building
- Consider societal impact of AI systems
- Follow responsible AI development practices
- Use knowledge for positive purposes

---

**Remember**: The goal is learning and understanding, not creating competitive advantages or circumventing fair play. Use this knowledge responsibly and ethically.

---

*For detailed technical information, see the full documentation in the `/docs` folder.*
