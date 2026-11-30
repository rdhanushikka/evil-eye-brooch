// Test 4: servo signal on D2, red to 5V, brown to GND.
// Each button press moves to the next angle: 0 -> 45 -> 90 -> 135 -> 180 -> 0
// Watch where it stops moving or buzzes: that is your servo's real limit.
const int angles[] = {0, 45, 90, 135, 180};
int idx = 0;
void servoDeg(float deg) {
  float us = 500 + deg * 2000.0 / 180.0;
  ledcWrite(D2, (uint32_t)(us * 16383.0 / 20000.0));
}
void setup() {
  Serial.begin(115200);
  pinMode(D1, INPUT_PULLUP);
  ledcAttach(D2, 50, 14);
  servoDeg(0);
  Serial.println("Servo at 0. Press button to step.");
}
void loop() {
  if (digitalRead(D1) == LOW) {
    idx = (idx + 1) % 5;
    servoDeg(angles[idx]);
    Serial.printf("Servo -> %d deg\n", angles[idx]);
    delay(300);
    while (digitalRead(D1) == LOW) delay(10);
  }
}
