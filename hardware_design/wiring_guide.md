# Hardware Wiring Guide - Arduino Aimbot Educational System

## Overview
This guide provides detailed wiring instructions for assembling the Arduino aimbot hardware components safely and correctly.

⚠️ **Safety First**: Always disconnect power before making wiring changes.

## Component List

### Required Components
| Component | Quantity | Specifications | Notes |
|-----------|----------|----------------|-------|
| Arduino Uno/Nano | 1 | Any compatible board | Uno recommended for beginners |
| Servo Motors | 2 | SG90 or similar (5V, <2A) | Standard hobby servos |
| Pan/Tilt Bracket | 1 | Compatible with servo size | 3D printed or purchased |
| USB Cable | 1 | Arduino compatible | A to B for Uno, A to Mini for Nano |
| Jumper Wires | 10+ | Male-to-male | Various colors recommended |
| Breadboard | 1 | Half-size minimum | Optional but helpful |
| Power Supply | 1 | 5V, 2A+ (optional) | For improved servo performance |

### Optional Components
- LEDs for status indication
- Resistors (220Ω) for LED current limiting
- Capacitors (100µF) for power smoothing
- External power jack connector
- Heat sinks for voltage regulators

## Basic Wiring Diagram

```
                    ┌─────────────────────────────────┐
                    │         Arduino Uno             │
                    │                                 │
                    │  ┌─────┐                       │
                    │  │ USB │                       │
                    │  └─────┘                       │
                    │                                 │
┌──────────────┐    │  Digital Pins                  │    ┌──────────────┐
│   Servo X    │    │  ┌─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┐    │    │   Servo Y    │
│   (Pan)      │    │  │0│1│2│3│4│5│6│7│8│9│0│1│2│    │    │   (Tilt)     │
│              │    │  └─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┘    │    │              │
│   Orange ────┼────┼────────────────────X           │    │   Orange ────┼────X
│   Red    ────┼────┼─ 5V                             │    │   Red    ────┼─ 5V
│   Brown  ────┼────┼─ GND                            │    │   Brown  ────┼─ GND
└──────────────┘    │                                 │    └──────────────┘
                    │  Power                          │
                    │  ┌────┬────┬────┬────┐         │
                    │  │5V  │3V3 │GND │VIN │         │
                    │  └────┴────┴────┴────┘         │
                    └─────────────────────────────────┘

Pin Assignments:
- Servo X (Pan):  Pin 9
- Servo Y (Tilt): Pin 10
- Status LED:     Pin 13 (built-in)
```

## Detailed Wiring Instructions

### Step 1: Prepare Components
1. **Identify servo wires**:
   - **Orange/Yellow**: Signal wire (PWM control)
   - **Red**: Power (+5V)
   - **Brown/Black**: Ground (GND)

2. **Check Arduino pins**:
   - Locate digital pins 9 and 10
   - Identify 5V and GND power pins
   - Note the built-in LED on pin 13

### Step 2: Power Connections
```
Power Rail Connections:
┌─────────────────┐
│ Arduino Power   │
├─────────────────┤
│ 5V  → Red wires from both servos
│ GND → Brown/Black wires from both servos
└─────────────────┘
```

**Important**: If using external power supply:
- Connect external 5V to servo power rails
- Keep Arduino GND connected to servo GND
- Arduino can be powered via USB or VIN

### Step 3: Signal Connections
```
Signal Connections:
┌──────────────────┐
│ Arduino → Servo  │
├──────────────────┤
│ Pin 9  → Servo X Signal (Orange)
│ Pin 10 → Servo Y Signal (Orange)
└──────────────────┘
```

### Step 4: Optional Status LED
```
LED Connections (Optional):
┌─────────────────────┐
│ Arduino → LED       │
├─────────────────────┤
│ Pin 2  → LED Anode (+) via 220Ω resistor
│ GND    → LED Cathode (-)
└─────────────────────┘
```

## Advanced Wiring Options

### Option 1: Breadboard Layout
```
Breadboard Wiring:
                  ┌─────────────────────────────┐
                  │        Breadboard           │
                  │                             │
     Red Rail → ──┤ + + + + + + + + + + + + + + + ├── ← 5V from Arduino
                  │                             │
    Blue Rail → ──┤ - - - - - - - - - - - - - - - ├── ← GND from Arduino
                  │                             │
                  │  ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐ ┌─┐   │
Signal Wires → ───┤  │ │ │ │ │ │ │ │ │ │ │ │   ├── ← To Arduino pins 9,10
                  │  └─┘ └─┘ └─┘ └─┘ └─┘ └─┘   │
                  └─────────────────────────────┘
```

### Option 2: External Power Supply
```
External Power Configuration:
                  ┌─────────────────┐
                  │ 5V Power Supply │
                  │     2A+         │
                  └────┬─────┬──────┘
                       │     │
                    5V │     │ GND
                       │     │
    ┌──────────────────┼─────┼──────────────────┐
    │ Arduino          │     │                  │
    │                  │     │                  │
    │ 5V ──────────────┘     │                  │
    │ GND ───────────────────┘                  │
    │                                           │
    │ Pin 9  ──── Servo X Signal                │
    │ Pin 10 ──── Servo Y Signal                │
    └───────────────────────────────────────────┘
                       │     │
                    5V │     │ GND
                       │     │
           ┌───────────┴─────┴───────────┐
           │    Both Servos Power        │
           │    (Red and Brown wires)    │
           └─────────────────────────────┘
```

## Mechanical Assembly

### Pan/Tilt Bracket Setup
```
Mechanical Assembly:
                    ┌─────────────┐
                    │   Camera    │ (Optional)
                    │  or Object  │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │ Tilt Servo  │ ← Servo Y
                    │   (Up/Down) │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │ Pan Servo   │ ← Servo X
                    │ (Left/Right)│
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │ Base Mount  │
                    └─────────────┘
```

### Servo Horn Alignment
1. **Center Position**: Set both servos to 90° before assembly
2. **Horn Attachment**: Attach servo horns at neutral position
3. **Movement Range**: Ensure full range without mechanical binding
4. **Secure Mounting**: Use provided screws for servo horns

## Wiring Best Practices

### Cable Management
- **Group wires**: Bundle power and signal wires separately
- **Strain relief**: Secure wires to prevent pulling on connections
- **Label wires**: Use tape or labels to identify connections
- **Route safely**: Keep wires away from moving mechanical parts

### Electrical Safety
- **Check polarity**: Red = positive, Brown/Black = negative
- **Current limits**: Don't exceed Arduino current capacity (40mA per pin)
- **External power**: Use external supply for multiple or high-torque servos
- **Fusing**: Consider fuse protection for external power supplies

### Connection Quality
- **Solid connections**: Ensure all connections are secure
- **No shorts**: Check for accidental wire bridges
- **Clean contacts**: Remove oxidation from pins and connectors
- **Test continuity**: Use multimeter to verify connections

## Troubleshooting Wiring Issues

### Servo Not Moving
1. **Check power**: Verify 5V and GND connections
2. **Signal wire**: Confirm PWM signal reaches servo
3. **Code upload**: Ensure Arduino sketch is uploaded correctly
4. **Serial monitor**: Check for error messages

### Erratic Movement
1. **Power supply**: Check voltage stability under load
2. **Interference**: Separate power and signal wires
3. **Capacitors**: Add power filtering capacitors
4. **Grounding**: Ensure solid ground connections

### Arduino Resets
1. **Current draw**: Servos may exceed Arduino power capacity
2. **External power**: Use separate 5V supply for servos
3. **Decoupling**: Add capacitors near power connections
4. **USB power**: USB may not provide sufficient current

## Testing Procedures

### Step-by-Step Testing
1. **Visual inspection**: Check all connections before power-on
2. **Multimeter check**: Verify voltages at key points
3. **Upload test code**: Use servo calibration sketch first
4. **Single servo test**: Test each servo individually
5. **Combined test**: Test both servos together
6. **Full system test**: Run complete aimbot software

### Voltage Measurements
```
Expected Voltages:
┌─────────────────┬──────────┐
│ Test Point      │ Voltage  │
├─────────────────┼──────────┤
│ Arduino 5V      │ 4.8-5.2V │
│ Arduino 3.3V    │ 3.1-3.5V │
│ Servo Power     │ 4.8-5.2V │
│ Signal Pins     │ 0-5V PWM │
└─────────────────┴──────────┘
```

## Schematic Symbols

### Component Symbols
```
Symbols Used:
Arduino:  ┌─────┐
          │ UNO │
          └─────┘

Servo:    ┌─┴─┐
          │ S │
          └───┘

Wire:     ────

Connection: ●

No Connection: ┼
```

## Additional Resources

### Servo Specifications
- **SG90 Servo**: 4.8-6V, 2.5kg/cm torque, 120° rotation
- **MG995 Servo**: 4.8-7.2V, 9.4kg/cm torque, 120° rotation
- **DS3218 Servo**: 4.8-6.8V, 21.5kg/cm torque, 270° rotation

### Wire Gauge Recommendations
- **Power wires**: 22-20 AWG for short runs
- **Signal wires**: 24-22 AWG sufficient
- **External power**: 18-16 AWG for higher current

### Tools Required
- Wire strippers
- Small screwdrivers
- Multimeter
- Soldering iron (for permanent connections)
- Heat shrink tubing
- Electrical tape

---

**Safety Reminder**: Always double-check connections before applying power. When in doubt, use a multimeter to verify connections and voltages.

For software setup after hardware assembly, see the Quick Start Guide.
