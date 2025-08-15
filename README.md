# Educational Arduino Aimbot - Computer Vision & Hardware Control Learning Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Educational Use](https://img.shields.io/badge/Purpose-Educational-green.svg)](https://github.com/your-username/arduino-aimbot-educational)
[![Arduino](https://img.shields.io/badge/Arduino-Compatible-blue.svg)](https://www.arduino.cc/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)

## ⚠️ **IMPORTANT DISCLAIMER**

**THIS PROJECT IS DESIGNED EXCLUSIVELY FOR EDUCATIONAL PURPOSES**

This repository contains educational materials for learning computer vision, machine learning, and hardware control systems. It is intended for:

- **Academic research and learning**
- **Computer science education**
- **Robotics and automation training**
- **AI/ML algorithm demonstration**

**NOT intended for:**
- Competitive gaming advantages
- Automated gameplay systems
- Circumventing game anti-cheat systems
- Any commercial or production use

**By using this code, you agree to use it responsibly and in compliance with all applicable laws, terms of service, and ethical guidelines.**

## 🎓 Educational Learning Objectives

This project teaches fundamental concepts in:

### Computer Vision & AI
- Object detection using YOLO neural networks
- Real-time image processing with OpenCV
- Target tracking and prediction algorithms
- Confidence scoring and filtering techniques

### Hardware Integration
- Arduino microcontroller programming
- Servo motor control and PWM signals
- Serial communication protocols
- Hardware safety systems and limits

### Mathematics & Algorithms
- Coordinate system transformations
- Velocity-based prediction models
- Control system theory (PID, dampening)
- Performance optimization techniques

## 🛡️ Safety & Legal Protections

### Built-in Safety Features
- **Hardware Safety Limits**: Servo bounds checking and timeout protection
- **Software Safeguards**: Emergency stop mechanisms and error handling
- **Ethical Guidelines**: Clear usage restrictions and educational focus
- **No Network Communication**: Completely offline operation

### Legal Compliance
- **Open Source License**: MIT License for educational sharing
- **No Proprietary Code**: All algorithms are educational implementations
- **Clear Attribution**: Proper licensing and attribution requirements
- **Educational Use Only**: Explicit limitations on commercial use

## 📋 Prerequisites

### Hardware Requirements
- Arduino Uno or Nano
- 2x Servo motors (SG90 or similar)
- Pan/tilt bracket assembly
- USB cable for Arduino
- Jumper wires and breadboard
- 5V power supply (recommended)

### Software Requirements
- Windows 10/11, macOS, or Linux
- Python 3.8 or higher
- Arduino IDE
- 8GB+ RAM (recommended)
- USB port for Arduino communication

### Knowledge Prerequisites
- Basic programming experience (Python/C++)
- Understanding of electronics fundamentals
- Familiarity with Arduino IDE
- Basic computer vision concepts

## 🚀 Quick Start Guide

### Step 1: Repository Setup
```bash
# Clone the repository
git clone https://github.com/your-username/arduino-aimbot-educational.git
cd arduino-aimbot-educational

# Read the license and educational guidelines
cat LICENSE.md
cat EDUCATIONAL_GUIDELINES.md
```

### Step 2: Hardware Assembly
1. Follow the detailed [Hardware Wiring Guide](hardware_design/wiring_guide.md)
2. Connect servos to Arduino pins 9 and 10
3. Ensure proper power supply connections
4. Verify all connections before powering on

### Step 3: Software Installation
```bash
# Run the automated setup (Windows)
.\setup_windows.bat

# Or manual setup (All platforms)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 4: Arduino Programming
1. Open Arduino IDE
2. Load `arduino_code/main_aimbot/main_aimbot.ino`
3. Select your Arduino board and COM port
4. Upload the sketch

### Step 5: System Testing
```bash
# Activate virtual environment
source venv/bin/activate  # Windows: venv\Scripts\activate

# Test all components
python python_vision/test_components.py

# Run calibration
python python_vision/setup_aimbot.py --calibrate
```

### Step 6: Educational Exploration
```bash
# Start the educational demonstration
python python_vision/aimbot_vision.py
```

## System Architecture

```
┌─────────────────┐    ┌──────────────┐    ┌─────────────────┐
│   Python CV     │────│   Serial     │────│    Arduino      │
│   Detection     │    │   Protocol   │    │   Servo Control │
└─────────────────┘    └──────────────┘    └─────────────────┘
         │                                           │
         │                                           │
    ┌────▼────┐                                 ┌────▼────┐
    │ Screen  │                                 │ Servo   │
    │ Capture │                                 │ Motors  │
    └─────────┘                                 └─────────┘
```

## Components Required

### Hardware:
- Arduino Uno/Nano
- 2x Servo Motors (SG90 or similar)
- Pan/Tilt bracket
- USB cable for Arduino
- Jumper wires
- Breadboard (optional)

### Software:
- Python 3.8+
- OpenCV
- PySerial
- NumPy
- Ultralytics YOLO (for object detection)
- Arduino IDE

## Features

### Computer Vision:
- Real-time object detection using YOLO
- Target classification and confidence scoring
- Field of View (FOV) management
- Prediction algorithms for moving targets
- Multi-target prioritization

### Hardware Control:
- Precise servo motor control
- Smooth movement algorithms
- Speed and acceleration control
- Calibration routines
- Safety limits and bounds checking

### Configuration:
- Extensive INI-based configuration
- Hot-reloading of settings
- Multiple profiles
- Keybind customization
- Visual overlay options

## Installation

1. **Hardware Setup:**
   ```
   Arduino Pin Connections:
   - Servo X (Pan): Pin 9
   - Servo Y (Tilt): Pin 10
   - Power: 5V and GND
   ```

2. **Software Installation:**
   ```bash
   pip install -r python_vision/requirements.txt
   ```

3. **Arduino Programming:**
   - Open `arduino_code/main_aimbot/main_aimbot.ino`
   - Upload to your Arduino board

## Usage

1. **Calibration:**
   ```bash
   python python_vision/setup_aimbot.py --calibrate
   ```

2. **Testing:**
   ```bash
   python python_vision/test_components.py
   ```

3. **Run System:**
   ```bash
   python python_vision/aimbot_vision.py
   ```

## Configuration

The system uses an INI configuration file with the following sections:

- `[Aimbot]` - Core targeting settings
- `[Color]` - Visual overlay colors
- `[Triggerbot]` - Automatic triggering
- `[Settings]` - General system settings
- `[RCS]` - Recoil compensation
- `[Prediction]` - Target prediction algorithms

## Safety & Ethics

This project is created purely for educational purposes to demonstrate:
- Computer vision techniques
- Hardware interfacing
- Real-time system design
- Configuration management

**Important Notes:**
- Only use in controlled, private environments
- Respect terms of service of any software
- Consider ethical implications of automation
- This is for learning, not competitive advantage

## Learning Objectives

After completing this project, you will understand:
1. Computer vision pipelines
2. Object detection and tracking
3. Serial communication protocols
4. Real-time system constraints
5. Hardware control systems
6. Configuration file management
7. Python-Arduino integration

## Contributing

This is an educational project. Contributions should focus on:
- Improving documentation
- Adding safety features
- Enhancing the learning experience
- Code clarity and comments

## License

This project is for educational purposes only. Use responsibly and ethically.
