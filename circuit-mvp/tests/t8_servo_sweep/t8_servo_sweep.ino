// Test 8: servo sweeps 0 -> 180 -> 0 forever on D2. No button needed.
// Also scans I2C once (D4/D5) to see if the Qwiic Button is reachable.
#include <Wire.h>

void servoDeg(float deg) {
  float us = 500 + deg * 2000.0 / 180.0;
  ledcWrite(D2, (uint32_t)(us * 16383.0 / 20000.0));
}

void scanI2C() {
  Wire.begin();
  int found = 0;
  for (uint8_t a = 1; a < 127; a++) {
    Wire.beginTransmission(a);
    if (Wire.endTransmission() == 0) { Serial.printf("I2C device at 0x%02X\n", a); found++; }
  }
  if (!found) Serial.println("I2C: nothing found (Qwiic Button not connected)");
}

void setup() {
  Serial.begin(115200);
  delay(1500);
  ledcAttach(D2, 50, 14);
  scanI2C();
  Serial.println("Sweeping servo on D2...");
}

void loop() {
  for (int d = 0; d <= 180; d += 2) { servoDeg(d); delay(15); }
  Serial.println("at 180");
  delay(500);
  for (int d = 180; d >= 0; d -= 2) { servoDeg(d); delay(15); }
  Serial.println("at 0");
  delay(500);
}
