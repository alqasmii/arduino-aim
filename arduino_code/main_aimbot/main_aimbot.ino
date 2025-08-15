/*
  Arduino Aimbot Hardware Controller - Educational Implementation
  ==============================================================
  
  This Arduino sketch controls servo motors for educational aimbot systems.
  It receives positioning commands via serial communication and translates
  them into precise servo movements for pan/tilt camera control.
  
  Hardware Connections:
  - Servo X (Pan): Pin 9
  - Servo Y (Tilt): Pin 10  
  - Power: 5V and GND
  - Serial: USB connection to computer
  
  Communication Protocol:
  - Baud Rate: 9600
  - Format: "X:angle,Y:angle\n"
  - Example: "X:90,Y:120\n"
  
  Educational Focus:
  - Servo motor control
  - Serial communication
  - Real-time positioning
  - Hardware interfacing
  - Safety limits and bounds checking
  
  Author: Educational Project
  Purpose: Learning embedded systems and hardware control
  License: Educational Use Only
*/

#include <Servo.h>

// Servo objects
Servo servoX;  // Pan servo (horizontal movement)
Servo servoY;  // Tilt servo (vertical movement)

// Pin definitions
const int SERVO_X_PIN = 9;   // Pan servo pin
const int SERVO_Y_PIN = 10;  // Tilt servo pin
const int LED_PIN = 13;      // Built-in LED for status indication

// Servo limits and constraints
const int SERVO_MIN = 0;     // Minimum servo angle
const int SERVO_MAX = 180;   // Maximum servo angle
const int SERVO_CENTER = 90; // Center position

// Movement parameters
int currentX = SERVO_CENTER;  // Current X position
int currentY = SERVO_CENTER;  // Current Y position
int targetX = SERVO_CENTER;   // Target X position
int targetY = SERVO_CENTER;   // Target Y position

// Smoothing and speed control
const int MOVE_DELAY = 15;    // Delay between movement steps (ms)
const int MAX_STEP_SIZE = 2;  // Maximum degrees per step for smoothing

// Communication variables
String inputString = "";      // String to hold incoming data
boolean stringComplete = false; // Whether the string is complete

// Timing variables
unsigned long lastMoveTime = 0;
unsigned long lastHeartbeat = 0;
const unsigned long HEARTBEAT_INTERVAL = 1000; // Heartbeat LED blink interval

// Status flags
boolean isConnected = false;
boolean isCalibrated = false;

void setup() {
  // Initialize serial communication
  Serial.begin(9600);
  
  // Initialize LED pin
  pinMode(LED_PIN, OUTPUT);
  
  // Attach servos to pins
  servoX.attach(SERVO_X_PIN);
  servoY.attach(SERVO_Y_PIN);
  
  // Move to center position
  servoX.write(SERVO_CENTER);
  servoY.write(SERVO_CENTER);
  
  // Reserve string buffer
  inputString.reserve(200);
  
  // Startup sequence - indicate system ready
  startupSequence();
  
  // Send ready signal
  Serial.println("ARDUINO_READY");
  
  // Debug information
  Serial.println("=== Arduino Aimbot Controller ===");
  Serial.println("Hardware initialized successfully");
  Serial.println("Waiting for positioning commands...");
  Serial.println("Format: X:angle,Y:angle");
  Serial.println("================================");
}

void loop() {
  // Handle incoming serial data
  if (stringComplete) {
    processCommand(inputString);
    inputString = "";
    stringComplete = false;
  }
  
  // Smooth servo movement
  smoothMovement();
  
  // Status LED heartbeat
  heartbeatLED();
  
  // Safety checks
  performSafetyChecks();
  
  // Small delay to prevent overwhelming the system
  delay(1);
}

void serialEvent() {
  /*
    SerialEvent occurs whenever new data comes in the hardware serial RX.
    This routine is run between each time loop() runs, so using delay inside
    loop can delay response. Multiple bytes of data may be available.
  */
  while (Serial.available()) {
    // Get the new byte
    char inChar = (char)Serial.read();
    
    // Add it to the inputString
    inputString += inChar;
    
    // If the incoming character is a newline, set a flag so the main loop can process it
    if (inChar == '\n') {
      stringComplete = true;
      isConnected = true;
    }
  }
}

void processCommand(String command) {
  /*
    Process incoming positioning commands
    Expected format: "X:angle,Y:angle"
    Example: "X:90,Y:120"
  */
  
  command.trim(); // Remove whitespace
  
  // Handle special commands
  if (command.equals("CALIBRATE")) {
    calibrateServos();
    return;
  } else if (command.equals("CENTER")) {
    centerServos();
    return;
  } else if (command.equals("STATUS")) {
    sendStatus();
    return;
  }
  
  // Parse X and Y values
  int xIndex = command.indexOf("X:");
  int yIndex = command.indexOf("Y:");
  int commaIndex = command.indexOf(",");
  
  if (xIndex == -1 || yIndex == -1 || commaIndex == -1) {
    Serial.println("ERROR:INVALID_FORMAT");
    return;
  }
  
  // Extract angle values
  String xString = command.substring(xIndex + 2, commaIndex);
  String yString = command.substring(yIndex + 2);
  
  int newX = xString.toInt();
  int newY = yString.toInt();
  
  // Validate angles
  if (newX < SERVO_MIN || newX > SERVO_MAX || newY < SERVO_MIN || newY > SERVO_MAX) {
    Serial.println("ERROR:ANGLE_OUT_OF_RANGE");
    return;
  }
  
  // Set new target positions
  targetX = newX;
  targetY = newY;
  
  // Debug output
  Serial.print("TARGET_SET:X=");
  Serial.print(targetX);
  Serial.print(",Y=");
  Serial.println(targetY);
}

void smoothMovement() {
  /*
    Implement smooth servo movement to target positions
    This prevents jerky movements and reduces mechanical stress
  */
  
  if (millis() - lastMoveTime < MOVE_DELAY) {
    return; // Not time to move yet
  }
  
  boolean moved = false;
  
  // Smooth X movement
  if (currentX != targetX) {
    int stepX = (targetX > currentX) ? min(MAX_STEP_SIZE, targetX - currentX) 
                                     : max(-MAX_STEP_SIZE, targetX - currentX);
    currentX += stepX;
    servoX.write(currentX);
    moved = true;
  }
  
  // Smooth Y movement  
  if (currentY != targetY) {
    int stepY = (targetY > currentY) ? min(MAX_STEP_SIZE, targetY - currentY)
                                     : max(-MAX_STEP_SIZE, targetY - currentY);
    currentY += stepY;
    servoY.write(currentY);
    moved = true;
  }
  
  if (moved) {
    lastMoveTime = millis();
    
    // Send position update
    Serial.print("POSITION:X=");
    Serial.print(currentX);
    Serial.print(",Y=");
    Serial.println(currentY);
  }
}

void calibrateServos() {
  /*
    Calibration routine - moves servos through full range
    to verify proper operation and find limits
  */
  
  Serial.println("CALIBRATION_START");
  
  // Move to center
  servoX.write(SERVO_CENTER);
  servoY.write(SERVO_CENTER);
  delay(1000);
  
  // Test X axis
  Serial.println("CALIBRATING_X_AXIS");
  for (int pos = SERVO_CENTER; pos <= SERVO_MAX; pos += 2) {
    servoX.write(pos);
    delay(20);
  }
  for (int pos = SERVO_MAX; pos >= SERVO_MIN; pos -= 2) {
    servoX.write(pos);
    delay(20);
  }
  for (int pos = SERVO_MIN; pos <= SERVO_CENTER; pos += 2) {
    servoX.write(pos);
    delay(20);
  }
  
  // Test Y axis
  Serial.println("CALIBRATING_Y_AXIS");
  for (int pos = SERVO_CENTER; pos <= SERVO_MAX; pos += 2) {
    servoY.write(pos);
    delay(20);
  }
  for (int pos = SERVO_MAX; pos >= SERVO_MIN; pos -= 2) {
    servoY.write(pos);
    delay(20);
  }
  for (int pos = SERVO_MIN; pos <= SERVO_CENTER; pos += 2) {
    servoY.write(pos);
    delay(20);
  }
  
  // Return to center
  currentX = SERVO_CENTER;
  currentY = SERVO_CENTER;
  targetX = SERVO_CENTER;
  targetY = SERVO_CENTER;
  servoX.write(SERVO_CENTER);
  servoY.write(SERVO_CENTER);
  
  isCalibrated = true;
  Serial.println("CALIBRATION_COMPLETE");
}

void centerServos() {
  /*
    Move servos to center position
  */
  targetX = SERVO_CENTER;
  targetY = SERVO_CENTER;
  Serial.println("CENTERING_SERVOS");
}

void sendStatus() {
  /*
    Send current system status
  */
  Serial.println("=== SYSTEM STATUS ===");
  Serial.print("Current Position - X: ");
  Serial.print(currentX);
  Serial.print(", Y: ");
  Serial.println(currentY);
  Serial.print("Target Position - X: ");
  Serial.print(targetX);
  Serial.print(", Y: ");
  Serial.println(targetY);
  Serial.print("Connected: ");
  Serial.println(isConnected ? "YES" : "NO");
  Serial.print("Calibrated: ");
  Serial.println(isCalibrated ? "YES" : "NO");
  Serial.println("====================");
}

void startupSequence() {
  /*
    Perform startup sequence to indicate system initialization
  */
  
  // LED sequence
  for (int i = 0; i < 3; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);
    delay(200);
  }
  
  // Servo movement sequence
  servoX.write(SERVO_CENTER - 30);
  servoY.write(SERVO_CENTER - 30);
  delay(500);
  
  servoX.write(SERVO_CENTER + 30);
  servoY.write(SERVO_CENTER + 30);
  delay(500);
  
  servoX.write(SERVO_CENTER);
  servoY.write(SERVO_CENTER);
  delay(500);
}

void heartbeatLED() {
  /*
    Blink LED to indicate system is running
  */
  if (millis() - lastHeartbeat >= HEARTBEAT_INTERVAL) {
    digitalWrite(LED_PIN, !digitalRead(LED_PIN));
    lastHeartbeat = millis();
  }
}

void performSafetyChecks() {
  /*
    Perform safety checks and emergency procedures
  */
  
  // Check for communication timeout
  static unsigned long lastCommandTime = 0;
  const unsigned long TIMEOUT_DURATION = 5000; // 5 seconds
  
  if (isConnected && (millis() - lastCommandTime > TIMEOUT_DURATION)) {
    // Communication lost - return to center position
    targetX = SERVO_CENTER;
    targetY = SERVO_CENTER;
    isConnected = false;
    Serial.println("WARNING:COMMUNICATION_TIMEOUT");
  }
  
  // Update last command time when connected
  if (isConnected) {
    lastCommandTime = millis();
  }
  
  // Servo position bounds checking (redundant safety)
  currentX = constrain(currentX, SERVO_MIN, SERVO_MAX);
  currentY = constrain(currentY, SERVO_MIN, SERVO_MAX);
  targetX = constrain(targetX, SERVO_MIN, SERVO_MAX);
  targetY = constrain(targetY, SERVO_MIN, SERVO_MAX);
}
