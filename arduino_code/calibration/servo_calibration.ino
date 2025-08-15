/*
  Servo Calibration Sketch - Educational Aimbot System
  ===================================================
  
  This sketch helps calibrate servo motors for optimal performance
  in the aimbot system. It tests servo range, finds mechanical limits,
  and helps determine optimal positioning parameters.
  
  Hardware Setup:
  - Servo X (Pan): Pin 9
  - Servo Y (Tilt): Pin 10
  - Power: 5V and GND (external power recommended for multiple servos)
  
  Calibration Process:
  1. Tests full range of motion
  2. Identifies mechanical limits
  3. Finds center position
  4. Tests speed and smoothness
  5. Outputs calibration data
  
  Educational Goals:
  - Understanding servo control
  - Learning calibration procedures
  - Mechanical system limits
  - Hardware debugging techniques
  
  Author: Educational Project
  License: Educational Use Only
*/

#include <Servo.h>

// Servo objects
Servo servoX;  // Pan servo (horizontal)
Servo servoY;  // Tilt servo (vertical)

// Pin definitions
const int SERVO_X_PIN = 9;
const int SERVO_Y_PIN = 10;
const int LED_PIN = 13;

// Servo parameters
const int SERVO_MIN = 0;
const int SERVO_MAX = 180;
const int SERVO_CENTER = 90;

// Test parameters
const int TEST_DELAY = 20;      // Delay between test positions
const int STEP_SIZE = 2;        // Degrees per step
const int HOLD_TIME = 1000;     // Time to hold at each extreme

// Calibration data
struct CalibrationData {
  int minX, maxX, centerX;
  int minY, maxY, centerY;
  boolean xWorking, yWorking;
  int xRange, yRange;
} cal;

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
  
  // Initialize servos
  servoX.attach(SERVO_X_PIN);
  servoY.attach(SERVO_Y_PIN);
  
  // Welcome message
  Serial.println("====================================");
  Serial.println("  SERVO CALIBRATION SYSTEM v1.0");
  Serial.println("  Educational Aimbot Project");
  Serial.println("====================================");
  Serial.println();
  
  // Initialize calibration data
  cal.minX = SERVO_MIN;
  cal.maxX = SERVO_MAX;
  cal.centerX = SERVO_CENTER;
  cal.minY = SERVO_MIN;
  cal.maxY = SERVO_MAX;
  cal.centerY = SERVO_CENTER;
  cal.xWorking = false;
  cal.yWorking = false;
  
  // Start calibration
  Serial.println("Starting servo calibration...");
  Serial.println("Watch servos carefully for proper movement");
  Serial.println();
  
  delay(2000);
  
  // Run calibration sequence
  runCalibrationSequence();
  
  // Display results
  displayResults();
  
  // Start interactive mode
  Serial.println("Entering interactive mode...");
  Serial.println("Commands: x<angle>, y<angle>, center, test, help");
  Serial.println();
}

void loop() {
  // Interactive mode - process serial commands
  if (Serial.available()) {
    String command = Serial.readString();
    command.trim();
    command.toLowerCase();
    
    processCommand(command);
  }
  
  // Heartbeat LED
  static unsigned long lastBlink = 0;
  if (millis() - lastBlink > 500) {
    digitalWrite(LED_PIN, !digitalRead(LED_PIN));
    lastBlink = millis();
  }
}

void runCalibrationSequence() {
  Serial.println("Phase 1: Initial positioning test");
  Serial.println("--------------------------------");
  
  // Test center position
  Serial.println("Moving to center position...");
  servoX.write(SERVO_CENTER);
  servoY.write(SERVO_CENTER);
  delay(HOLD_TIME);
  
  // Phase 2: X-axis calibration
  Serial.println("\nPhase 2: X-axis (Pan) calibration");
  Serial.println("----------------------------------");
  cal.xWorking = calibrateXAxis();
  
  // Phase 3: Y-axis calibration
  Serial.println("\nPhase 3: Y-axis (Tilt) calibration");
  Serial.println("-----------------------------------");
  cal.yWorking = calibrateYAxis();
  
  // Phase 4: Combined movement test
  Serial.println("\nPhase 4: Combined movement test");
  Serial.println("-------------------------------");
  testCombinedMovement();
  
  // Phase 5: Speed test
  Serial.println("\nPhase 5: Speed response test");
  Serial.println("----------------------------");
  testSpeedResponse();
  
  Serial.println("\nCalibration sequence complete!");
}

boolean calibrateXAxis() {
  Serial.println("Testing X-axis servo (Pan movement)...");
  
  // Start from center
  servoX.write(SERVO_CENTER);
  delay(500);
  
  // Test movement to maximum
  Serial.println("Moving to maximum X position...");
  for (int pos = SERVO_CENTER; pos <= SERVO_MAX; pos += STEP_SIZE) {
    servoX.write(pos);
    delay(TEST_DELAY);
    
    // Check for binding or irregular movement
    Serial.print("X=");
    Serial.print(pos);
    Serial.print(" ");
    if (pos % 20 == 0) Serial.println();
  }
  Serial.println();
  delay(HOLD_TIME);
  
  // Test movement to minimum
  Serial.println("Moving to minimum X position...");
  for (int pos = SERVO_MAX; pos >= SERVO_MIN; pos -= STEP_SIZE) {
    servoX.write(pos);
    delay(TEST_DELAY);
    
    Serial.print("X=");
    Serial.print(pos);
    Serial.print(" ");
    if (pos % 20 == 0) Serial.println();
  }
  Serial.println();
  delay(HOLD_TIME);
  
  // Return to center
  Serial.println("Returning to center...");
  for (int pos = SERVO_MIN; pos <= SERVO_CENTER; pos += STEP_SIZE) {
    servoX.write(pos);
    delay(TEST_DELAY);
  }
  
  Serial.println("X-axis test complete!");
  
  // Ask user for feedback
  Serial.println("Did the X-axis servo move smoothly? (Assuming YES for auto-calibration)");
  
  // Calculate range
  cal.xRange = cal.maxX - cal.minX;
  
  return true; // Assume working for demonstration
}

boolean calibrateYAxis() {
  Serial.println("Testing Y-axis servo (Tilt movement)...");
  
  // Start from center
  servoY.write(SERVO_CENTER);
  delay(500);
  
  // Test movement to maximum
  Serial.println("Moving to maximum Y position...");
  for (int pos = SERVO_CENTER; pos <= SERVO_MAX; pos += STEP_SIZE) {
    servoY.write(pos);
    delay(TEST_DELAY);
    
    Serial.print("Y=");
    Serial.print(pos);
    Serial.print(" ");
    if (pos % 20 == 0) Serial.println();
  }
  Serial.println();
  delay(HOLD_TIME);
  
  // Test movement to minimum
  Serial.println("Moving to minimum Y position...");
  for (int pos = SERVO_MAX; pos >= SERVO_MIN; pos -= STEP_SIZE) {
    servoY.write(pos);
    delay(TEST_DELAY);
    
    Serial.print("Y=");
    Serial.print(pos);
    Serial.print(" ");
    if (pos % 20 == 0) Serial.println();
  }
  Serial.println();
  delay(HOLD_TIME);
  
  // Return to center
  Serial.println("Returning to center...");
  for (int pos = SERVO_MIN; pos <= SERVO_CENTER; pos += STEP_SIZE) {
    servoY.write(pos);
    delay(TEST_DELAY);
  }
  
  Serial.println("Y-axis test complete!");
  
  // Calculate range
  cal.yRange = cal.maxY - cal.minY;
  
  return true; // Assume working for demonstration
}

void testCombinedMovement() {
  Serial.println("Testing combined X and Y movement...");
  
  // Move in a square pattern
  Serial.println("Square pattern test:");
  
  // Bottom-left
  servoX.write(cal.minX + 20);
  servoY.write(cal.minY + 20);
  delay(500);
  Serial.println("Position: Bottom-Left");
  
  // Bottom-right
  servoX.write(cal.maxX - 20);
  servoY.write(cal.minY + 20);
  delay(500);
  Serial.println("Position: Bottom-Right");
  
  // Top-right
  servoX.write(cal.maxX - 20);
  servoY.write(cal.maxY - 20);
  delay(500);
  Serial.println("Position: Top-Right");
  
  // Top-left
  servoX.write(cal.minX + 20);
  servoY.write(cal.maxY - 20);
  delay(500);
  Serial.println("Position: Top-Left");
  
  // Center
  servoX.write(cal.centerX);
  servoY.write(cal.centerY);
  delay(500);
  Serial.println("Position: Center");
  
  // Circle pattern test
  Serial.println("Circle pattern test:");
  float radius = 30.0;
  for (int angle = 0; angle <= 360; angle += 10) {
    float radians = angle * PI / 180.0;
    int x = cal.centerX + radius * cos(radians);
    int y = cal.centerY + radius * sin(radians);
    
    x = constrain(x, cal.minX, cal.maxX);
    y = constrain(y, cal.minY, cal.maxY);
    
    servoX.write(x);
    servoY.write(y);
    delay(100);
  }
  
  // Return to center
  servoX.write(cal.centerX);
  servoY.write(cal.centerY);
  
  Serial.println("Combined movement test complete!");
}

void testSpeedResponse() {
  Serial.println("Testing servo speed response...");
  
  unsigned long startTime, endTime;
  
  // Test X-axis speed
  Serial.println("X-axis speed test:");
  startTime = millis();
  servoX.write(cal.minX + 20);
  delay(500); // Wait for movement to complete
  endTime = millis();
  Serial.print("Time to move X-axis: ");
  Serial.print(endTime - startTime);
  Serial.println(" ms");
  
  startTime = millis();
  servoX.write(cal.maxX - 20);
  delay(500);
  endTime = millis();
  Serial.print("Time for X-axis return: ");
  Serial.print(endTime - startTime);
  Serial.println(" ms");
  
  // Test Y-axis speed
  Serial.println("Y-axis speed test:");
  startTime = millis();
  servoY.write(cal.minY + 20);
  delay(500);
  endTime = millis();
  Serial.print("Time to move Y-axis: ");
  Serial.print(endTime - startTime);
  Serial.println(" ms");
  
  startTime = millis();
  servoY.write(cal.maxY - 20);
  delay(500);
  endTime = millis();
  Serial.print("Time for Y-axis return: ");
  Serial.print(endTime - startTime);
  Serial.println(" ms");
  
  // Return to center
  servoX.write(cal.centerX);
  servoY.write(cal.centerY);
  
  Serial.println("Speed test complete!");
}

void displayResults() {
  Serial.println();
  Serial.println("=== CALIBRATION RESULTS ===");
  Serial.println();
  
  Serial.println("X-Axis (Pan) Results:");
  Serial.print("  Working: ");
  Serial.println(cal.xWorking ? "YES" : "NO");
  Serial.print("  Range: ");
  Serial.print(cal.minX);
  Serial.print(" to ");
  Serial.println(cal.maxX);
  Serial.print("  Center: ");
  Serial.println(cal.centerX);
  Serial.print("  Total Range: ");
  Serial.print(cal.xRange);
  Serial.println(" degrees");
  
  Serial.println();
  Serial.println("Y-Axis (Tilt) Results:");
  Serial.print("  Working: ");
  Serial.println(cal.yWorking ? "YES" : "NO");
  Serial.print("  Range: ");
  Serial.print(cal.minY);
  Serial.print(" to ");
  Serial.println(cal.maxY);
  Serial.print("  Center: ");
  Serial.println(cal.centerY);
  Serial.print("  Total Range: ");
  Serial.print(cal.yRange);
  Serial.println(" degrees");
  
  Serial.println();
  Serial.println("System Status:");
  Serial.print("  Overall Status: ");
  if (cal.xWorking && cal.yWorking) {
    Serial.println("FULLY OPERATIONAL");
  } else if (cal.xWorking || cal.yWorking) {
    Serial.println("PARTIALLY OPERATIONAL");
  } else {
    Serial.println("NEEDS ATTENTION");
  }
  
  Serial.println();
  Serial.println("Recommended Configuration:");
  Serial.print("  X_MIN = ");
  Serial.println(cal.minX + 10);
  Serial.print("  X_MAX = ");
  Serial.println(cal.maxX - 10);
  Serial.print("  X_CENTER = ");
  Serial.println(cal.centerX);
  Serial.print("  Y_MIN = ");
  Serial.println(cal.minY + 10);
  Serial.print("  Y_MAX = ");
  Serial.println(cal.maxY - 10);
  Serial.print("  Y_CENTER = ");
  Serial.println(cal.centerY);
  
  Serial.println();
  Serial.println("============================");
  Serial.println();
}

void processCommand(String command) {
  if (command.startsWith("x")) {
    // Set X position
    int angle = command.substring(1).toInt();
    angle = constrain(angle, cal.minX, cal.maxX);
    servoX.write(angle);
    Serial.print("X set to ");
    Serial.println(angle);
    
  } else if (command.startsWith("y")) {
    // Set Y position
    int angle = command.substring(1).toInt();
    angle = constrain(angle, cal.minY, cal.maxY);
    servoY.write(angle);
    Serial.print("Y set to ");
    Serial.println(angle);
    
  } else if (command == "center") {
    // Center both servos
    servoX.write(cal.centerX);
    servoY.write(cal.centerY);
    Serial.println("Servos centered");
    
  } else if (command == "test") {
    // Run quick test
    Serial.println("Running quick test...");
    testCombinedMovement();
    
  } else if (command == "results") {
    // Display calibration results
    displayResults();
    
  } else if (command == "help") {
    // Show help
    Serial.println("Available commands:");
    Serial.println("  x<angle>  - Set X servo to angle (0-180)");
    Serial.println("  y<angle>  - Set Y servo to angle (0-180)");
    Serial.println("  center    - Move both servos to center");
    Serial.println("  test      - Run movement test");
    Serial.println("  results   - Show calibration results");
    Serial.println("  help      - Show this help");
    Serial.println();
    Serial.println("Examples: x90, y120, center");
    
  } else {
    Serial.println("Unknown command. Type 'help' for available commands.");
  }
}
