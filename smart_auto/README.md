# Raspberry Pi Home Automation System (Flask + GPIO)

This project is a simple IoT-based home automation system built using Python Flask and Raspberry Pi GPIO. It allows users to control LEDs remotely through a web browser.

---

##  Features
- Web-based LED control interface
- Control multiple LEDs (ON/OFF)
- Raspberry Pi GPIO integration
- REST-style URL commands
- Simple and lightweight Flask backend

---

## How It Works
The Flask server runs on the Raspberry Pi and listens for HTTP requests.

Example routes:
- `/led/led1/on` → Turns LED 1 ON
- `/led/led1/off` → Turns LED 1 OFF

Each LED is connected to a GPIO pin and controlled through Python.

---

## GPIO Pin Configuration
- LED 1 → GPIO 17  
- LED 2 → GPIO 27  
- LED 3 → GPIO 22  

---

##  Technologies Used
- Python 3
- Flask
- Raspberry Pi GPIO (RPi.GPIO)
- HTML/CSS (Frontend UI)

---

## Project Structure
smart_Auto
-app.py
-index.html

---

## ▶️ How to Run

1. Install dependencies:
bash
pip install flask RPi.GPIO