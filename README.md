# 🕹️ Wireless 3D Sprite Control

## 📖 Project Description
This project demonstrates how to control a 3D sprite wirelessly using a joystick connected to an Arduino UNO and an HC-05 Bluetooth module.  
The joystick sends analog input data to the Arduino, which transmits it over Bluetooth.  
A Python program receives this data and visualizes a 3D sprite that moves according to the joystick’s direction.

---

## ⚙️ Components and Tools Used
**Hardware:**
- Arduino UNO
- HC-05 Bluetooth module
- Joystick module
- Jumper wires
- Breadboard (optional)

**Software:**
- Arduino IDE
- Python 3
- Libraries:
  - `pyserial`
  - `vpython`

---

## 🔌 Circuit Connections

### Joystick → Arduino
| Joystick Pin | Arduino Pin |
|---------------|--------------|
| VCC | 5V |
| GND | GND |
| VRx | A0 |
| VRy | A1 |
| SW | D2 |

### HC-05 → Arduino
| HC-05 Pin | Arduino Pin |
|------------|-------------|
| VCC | 5V |
| GND | GND |
| TXD | RX (D0) |
| RXD | TX (D1) |

> ⚠️ **Note:** Upload the Arduino sketch before connecting the HC-05 module.

---

## 💻 Arduino Code
File: `wireless_joystick.ino`  
**Purpose:** Reads the joystick’s X, Y, and button values and sends them to the computer over Bluetooth.

---

## 🐍 Python Code
File: `sprite_control.py`  
**Purpose:** Receives joystick data from the HC-05 module and moves a 3D sprite (cube or ball) in real time using VPython.

---

## 🚀 How to Run the Project

1. Upload the Arduino sketch to your Arduino UNO.  
2. Pair your **HC-05** Bluetooth module with your computer (default PIN: `1234` or `0000`).  
3. Find the correct COM port (e.g., `COM5` on Windows or `/dev/rfcomm0` on Linux).  
4. Install the required Python libraries:
   ```bash
   pip install vpython pyserial
