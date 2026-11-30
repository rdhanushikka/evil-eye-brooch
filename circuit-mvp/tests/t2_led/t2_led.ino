// Test 2: your LED on D3 (through 220 ohm). Blinks once per second.
void setup() {
  Serial.begin(115200);
  pinMode(D3, OUTPUT);
}
void loop() {
  digitalWrite(D3, HIGH); Serial.println("LED on");  delay(500);
  digitalWrite(D3, LOW);  Serial.println("LED off"); delay(500);
}
