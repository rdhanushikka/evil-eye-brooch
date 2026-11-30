// Test 7: SparkFun Qwiic Button + servo.
// Qwiic cable: black -> GND row, red -> 3V3 row, blue -> D4 (SDA), yellow -> D5 (SCL)
// Each press: button LED lights, servo steps 0 -> 45 -> 90 -> 135 -> 180 -> 0
#include <Wire.h>
#include <SparkFun_Qwiic_Button.h>

QwiicButton button;
const int angles[] = {0, 45, 90, 135, 180};
int idx = 0;

void servoDeg(float deg) {
  float us = 500 + deg * 2000.0 / 180.0;
  ledcWrite(D2, (uint32_t)(us * 16383.0 / 20000.0));
}

void setup() {
  Serial.begin(115200);
  delay(1500);
  ledcAttach(D2, 50, 14);
  servoDeg(0);
  Wire.begin();  // XIAO: SDA = D4, SCL = D5
  if (!button.begin()) {
    Serial.println("FAIL: Qwiic Button not found. Check the 4 wires.");
    while (true) delay(1000);
  }
  button.LEDoff();
  Serial.println("Qwiic Button OK. Press it.");
}

void loop() {
  static bool was = false;
  bool now = button.isPressed();
  if (now && !was) {
    idx = (idx + 1) % 5;
    servoDeg(angles[idx]);
    Serial.printf("PRESSED -> servo %d deg\n", angles[idx]);
  }
  if (now != was) {
    if (now) button.LEDon(100); else button.LEDoff();
    was = now;
  }
  delay(20);
}
