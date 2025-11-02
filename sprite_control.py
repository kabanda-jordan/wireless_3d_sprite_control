# ======================
# Python Wireless 3D Sprite Controller
# ======================

import serial
from vpython import box, vector, rate

# Adjust the COM port to match your Bluetooth (e.g., "COM5" or "/dev/rfcomm0")
bluetooth_port = "COM5"
baud_rate = 9600

try:
    arduino = serial.Serial(bluetooth_port, baud_rate, timeout=1)
    print("Connected to Arduino on", bluetooth_port)
except:
    print("⚠️ Could not connect to Bluetooth device.")
    exit()

# Create 3D environment
sprite = box(pos=vector(0, 0, 0), size=vector(1, 1, 1), color=vector(0, 0.6, 1))
speed = 0.05

while True:
    rate(30)  # 30 frames per second

    data = arduino.readline().decode('utf-8').strip()
    if data:
        try:
            x, y, btn = data.split(',')
            x = int(x)
            y = int(y)
            btn = int(btn)

            # Convert to movement
            sprite.pos.x += x * speed / 100
            sprite.pos.y += y * speed / 100

            # Reset sprite on button press
            if btn == 0:
                sprite.pos = vector(0, 0, 0)

        except ValueError:
            pass
