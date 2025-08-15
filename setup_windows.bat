@echo off
echo =====================================
echo Arduino Aimbot Setup for Windows
echo Educational Computer Vision System
echo =====================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo Python detected. Checking version...
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set python_version=%%i
echo Python version: %python_version%

:: Create virtual environment
echo.
echo Creating virtual environment...
python -m venv aimbot_env
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

:: Activate virtual environment
echo Activating virtual environment...
call aimbot_env\Scripts\activate.bat

:: Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

:: Install requirements
echo.
echo Installing required packages...
if exist python_vision\requirements.txt (
    pip install -r python_vision\requirements.txt
    if %errorlevel% neq 0 (
        echo WARNING: Some packages failed to install
        echo You may need to install them manually
    ) else (
        echo SUCCESS: All packages installed
    )
) else (
    echo ERROR: requirements.txt not found
    echo Make sure you're running this from the project root directory
    pause
    exit /b 1
)

:: Download YOLO model
echo.
echo Downloading YOLO model (this may take a moment)...
python -c "from ultralytics import YOLO; model = YOLO('yolov8n.pt')" 2>nul
if %errorlevel% equ 0 (
    echo SUCCESS: YOLO model downloaded
) else (
    echo WARNING: YOLO model download failed - will download on first use
)

:: Create config file if it doesn't exist
echo.
echo Setting up configuration...
if not exist config.ini (
    echo Creating default configuration file...
    python python_vision\setup_aimbot.py >nul 2>&1
)

:: Check for Arduino IDE
echo.
echo Checking for Arduino IDE...
if exist "C:\Program Files (x86)\Arduino\arduino.exe" (
    echo SUCCESS: Arduino IDE found
) else if exist "C:\Users\%USERNAME%\AppData\Local\Arduino15\arduino.exe" (
    echo SUCCESS: Arduino IDE found
) else (
    echo WARNING: Arduino IDE not found
    echo Please install Arduino IDE from arduino.cc
)

:: Display completion message
echo.
echo =====================================
echo Setup Complete!
echo =====================================
echo.
echo Next steps:
echo 1. Connect your Arduino via USB
echo 2. Upload the Arduino sketch:
echo    - Open Arduino IDE
echo    - Load: arduino_code\main_aimbot\main_aimbot.ino
echo    - Select your board and COM port
echo    - Upload the sketch
echo.
echo 3. Test the system:
echo    aimbot_env\Scripts\activate
echo    python python_vision\test_components.py
echo.
echo 4. Run the aimbot:
echo    python python_vision\aimbot_vision.py
echo.
echo For detailed instructions, see docs\quick_start_guide.md
echo.
echo REMEMBER: This is for educational purposes only!
echo.
pause
