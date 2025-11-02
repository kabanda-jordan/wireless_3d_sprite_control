// ======================
// Arduino Wireless Joystick Sender
// ======================

const int joyX = A0;   // Joystick X-axis
const int joyY = A1;   // Joystick Y-axis
const int joyBtn = 2;  // Joystick button

int xValue, yValue, btnValue;

void setup() {
  Serial.begin(9600);  // Bluetooth HC-05 default baud rate
  pinMode(joyBtn, INPUT_PULLUP);
}

void loop() {
  xValue = analogRead(joyX);
  yValue = analogRead(joyY);
  btnValue = digitalRead(joyBtn);

  // Map joystick values (0–1023) to (-100 to 100)
  int mappedX = map(xValue, 0, 1023, -100, 100);
  int mappedY = map(yValue, 0, 1023, -100, 100);

  // Send data as "x,y,button"
  Serial.print(mappedX);
  Serial.print(",");
  Serial.print(mappedY);
  Serial.print(",");
  Serial.println(btnValue);

  delay(100);  // Adjust for smoother movement
}
